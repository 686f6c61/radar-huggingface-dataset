# 4ltena/combu-v4-1.3m

## Resumen

Combu v4-1.3m (identificado en la model card como Combu v4-1.4M) es un modelo de lenguaje compacto desarrollado por el usuario 4ltena, disenado especificamente para la conversion de entrada japonesa (IME, Input Method Editor) en dispositivos de borde. Se trata de la variante insignia de la familia Combu v4 (DeltaStream v2), una arquitectura de secuencia completamente densa que prescinde de atencion, de cache KV, de softmax y de mezcla de expertos, con un objetivo de memoria estrictamente O(1) y latencia de milisegundos en CPU pura en Rust.

El modelo emplea una arquitectura hibrida denominada DeltaStream v2, que combina un ancla MinGRU en la primera capa con tres bloques StateFlow basados en Gated DeltaNet, organizados en dos bucles bidireccionales sobre cuatro capas fisicas (ocho capas efectivas). Con 1.394.181 parametros en el backbone (1.413.692 con la cabeza de atencion de conjunto BiDIV de la etapa 2), un vocabulario de 16.384 tokens BPE que cubre el 100% de los caracteres JIS Nivel 1 y Nivel 2 en un solo token, y un estado recurrente constante de 64,25 KB en FP32, el modelo esta optimizado para inferencia en el borde con un binario de tan solo 1,82 MB en cuantizacion Q8_0.

Su relevancia actual radica en que demuestra que es posible obtener conversiones IME de calidad competitiva (66,5% de acierto top-1 en el benchmark AJIMEE-200 frente al 53,0% de la lattice base) con un modelo de menos de 1,5 millones de parametros y latencias p50 de aproximadamente 1,18 ms en CPU de escritorio, sin necesidad de GPU ni de frameworks de inferencia pesados. No obstante, es importante senalar que el repositorio actualmente solo contiene codigo de modelado, configuracion, tokenizador y artefactos auxiliares; los pesos entrenados no estan publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream v2 (MinGRU anchor + 3x StateFlow Gated DeltaNet, densa, sin atencion, sin MoE, sin softmax) |
| Parametros totales | 1.394.181 (backbone); 1.413.692 con cabeza BiDIV de etapa 2 |
| Parametros activos | No aplica (modelo denso, sin MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (1,82 MB), mixta Q4_0/Q8_0 (1,46 MB) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / .dsv4 (pesos no publicados aun); configuracion JSON y codigo PyTorch disponibles |

## Arquitectura y entrenamiento

La arquitectura DeltaStream v2 se compone de cuatro capas fisicas recorridas en dos bucles bidireccionales (BiLoop), lo que da ocho capas efectivas con RMSNorm tipo sandwich y escalado residual por bucle. La capa 0 actua como ancla suave mediante MinGRU, mientras que las tres capas restantes implementan StateFlow, un mecanismo de transporte de estado matricial entre capas en una sola pasada. Los bloques incorporan primitivas especificas: FWHT-ConvGate (transformada de Walsh-Hadamard de bloque 32 con rango 16 y kernel 5) y DeltaFFN (SwiGLU denso modulado por estado con `dense_ff=256` y `mod_norm`). Ademas, la capa 0 incluye una memoria lexica de bigramas mediante engram de 3 hashes con dimensiones 1.024 x 16 x 3. El estado recurrente es constante de 64,25 KB en FP32 (65.792 bytes) y no requiere cache KV.

El entrenamiento se realizo integramente en PyTorch mediante el framework `cuOx`, con 979,2 millones de tokens en la etapa 1 mas autodestilacion BiLoop, seguido de una etapa 2 de destilacion BiDIV con 432.000 elementos. El tokenizador es un BPE japones de 16.384 tokens con cobertura de un solo token para los 2.965 caracteres JIS Nivel 1, los 3.390 de JIS Nivel 2 y 787 variantes Mozc/Kanken, con fallback de bytes UTF-8 sin perdida. La innovacion principal es la eliminacion total de atencion y softmax en favor de estados recurrentes y transporte matricial entre capas, lo que permite memoria O(1) y despliegue en CPU pura.

## Capacidades

- Generacion de texto y conversion de entrada japonesa (IME): transforma lecturas kana en texto kanji/mixto con soporte de frases largas.
- Razonamiento secuencial ligero sobre secuencias cortas y medianas, orientado a la desambiguacion de conversiones.
- Cobertura lexica completa de JIS Nivel 1, JIS Nivel 2 y variantes Mozc/Kanken en un solo token.
- Manejo de caracteres raros y fuera de vocabulario mediante fallback de bytes UTF-8 sin perdida.
- Inferencia con memoria constante O(1) y sin cache KV, adecuada para entornos con restricciones severas de memoria.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso complejo (no documentado).
- Capacidades multilingues limitadas al japones; no se documenta soporte de otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Conversion IME en dispositivos de borde: el modelo convierte lecturas kana a kanji en tiempo real con latencias p50 de 0,45 a 1,84 ms en CPU, lo que lo hace adecuado para teclados japoneses en moviles y sistemas embebidos sin GPU.
- Teclados japoneses en navegador o escritorio: con un binario de 1,46-1,82 MB y estado recurrente de 64,25 KB, puede integrarse en clientes ligeros o extensiones sin dependencias de framework pesado.
- Procesamiento de texto japones en dispositivos IoT: la memoria O(1) y la ausencia de cache KV permiten ejecutar el modelo en microcontroladores o SoCs con RAM limitada.
- Desambiguacion de frases largas en entradas de formularios: el benchmark LREC-50 muestra una mejora de 10-12 puntos sobre la lattice base, util para conversion de clausulas largas en aplicaciones de escritorio.
- Normalizacion y conversion de variantes kanji raras: la cobertura de variantes Mozc/Kanken y el fallback UTF-8 permiten manejar nombres propios y terminos especializados.
- Prototipado de investigacion en arquitecturas sin atencion: el codigo de modelado y la configuracion publicados permiten reproducir la arquitectura y experimentar con estados recurrentes en entornos academicos.

## Benchmarks y rendimiento

Resultados verificados en CPU pura Rust (Ryzen 9 9950X en reposo, `combu-e2e`, Q8_0 1,82 MB):

| Suite | Lattice top-1 | Combu v4 (K=8, 4T) | Combu v4 (K=20, 4T) | p50 E2E (K=8, 4T) |
|---|---:|---:|---:|---:|
| AJIMEE-200 (IME dificil) | 53,00% | 66,50% (+13,50 pt) | 69,50% (+16,50 pt) | 1,183 ms |
| DEV500 (conversion held-out) | 45,40% | 50,60% (+5,20 pt) | 51,00% (+5,60 pt) | 1,173 ms (p95 2,400 ms) |
| LREC-50 (clausulas largas) | 24,00% | 34,00% (+10,00 pt) | 36,00% (+12,00 pt) | 1,835 ms |
| Everyday-207 | 85,99% | 86,47% (+0,48 pt) | 86,47% (+0,48 pt) | 0,538 ms |
| Newwords-53 | 83,02% | 83,02% | 83,02% | 0,625 ms |
| JIS2-Kanken-Variants-60 | 60,00% | 60,00% | 61,67% (+1,67 pt) | 0,451 ms |

Con cuantizacion mixta Q4_0/Q8_0 (1,46 MB), AJIMEE-200 mantiene 66,50% en K=8 y 68,50% en K=20. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para CPU pura y no requiere GPU.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU con extensiones AVX-512.
- Cabe en GPU consumer: no relevante; el binario de 1,46-1,82 MB y el estado de 64,25 KB caben en cualquier dispositivo con unos pocos megabytes de RAM.
- Opciones de despliegue: runtime propietario `combu-e2e` en Rust puro con AVX-512; integracion via `transformers` con `trust_remote_code=True` para el codigo de modelado (sin pesos publicados).
- Latencia y throughput estimados: p50 de 0,451 a 1,835 ms segun suite en Ryzen 9 9950X; p95 de 2,400 ms en DEV500; con 8 hilos, 1,133 ms en AJIMEE-200 y 1,059 ms con early-exit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v4-1.3m | 1,394 M | No disponible | IME japones, sin atencion, CPU | Apache 2.0 | Codigo y tokenizador; pesos no publicados |
| Modelos IME basados en transformers (p. ej. variantes Mozc/Google IME) | No disponible | No disponible | Conversion estadistica/neuronal | Variable | No disponible en la informacion |
| Modelos de lenguaje pequenos para borde (p. ej. familias <10M) | No disponible | No disponible | Transformer denso | Variable | No disponible en la informacion |

No se dispone de datos comparativos verificables de modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos entrenados no estan publicados; el repositorio solo contiene configuracion, codigo de modelado, tokenizador y artefactos auxiliares, por lo que no es posible ejecutar inferencia real desde Hugging Face.
- El modelo esta especializado exclusivamente en japones; no se documenta soporte de otros idiomas.
- La longitud de contexto no esta especificada, lo que impide evaluar su comportamiento en secuencias largas.
- Riesgo de alucinacion y errores de conversion en terminos especializados, nombres propios o vocabulario fuera de JIS/Kanken.
- No se documentan sesgos conocidos, pero al estar entrenado para IME japones puede reflejar sesgos lexicos del corpus de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos limita su aplicacion practica inmediata.
- El rendimiento reportado depende de CPU con AVX-512 y del runtime propietario `combu-e2e`; no se garantiza en otras plataformas.
- No dispone de tool calling, agentes ni capacidades multimodales, lo que restringe su uso a tareas de conversion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v4-1.3m
- Repositorio de codigo y configuracion: incluido en el repositorio de Hugging Face (archivos `configuration_combu_v4.py`, `modeling_combu_v4.py`, `config.json`, `tokenizer.json`, `combu_jis2_16k.ctok`, `combu_jis2_16k_v2.glyph`)
- Figura de arquitectura: `assets/combu_v4_architecture.png` (incluida en el repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la busqueda web disponible.
