# 4ltena/combu-v4-1.4m

## Resumen

Combu v4-1.4M es un modelo de lenguaje compacto desarrollado por el usuario 4ltena, orientado especificamente a la conversion de entrada japonesa (IME, Input Method Editor). Se presenta como el miembro mas pequeno de la familia Combu v4, tambien denominada DeltaStream v2, y su proposito es sustituir la atencion clasica por una arquitectura recurrente de estado con memoria constante, pensada para ejecutarse en CPU pura en Rust con latencias de milisegundos.

La arquitectura abandona por completo los mecanismos de atencion y softmax: combina un ancla MinGRU con tres capas StateFlow de tipo Gated DeltaNet, todo denso y sin mezcla de expertos. El estado recurrente ocupa 64,25 KB en FP32 y no requiere cache KV, lo que lo hace apto para entornos edge y dispositivos sin GPU. El modelo tiene 1.394.181 parametros en el backbone (1.413.692 con la cabeza de atencion de conjunto de la etapa 2) y una ventana de contexto que no se explicita en la informacion disponible.

Es relevante ahora porque demuestra que un modelo de menos de 1,5 millones de parametros puede superar a un motor de lattice convencional en tareas de conversion de kana a kanji, con incrementos de hasta 16,5 puntos porcentuales en el benchmark AJIMEE-200. No obstante, el repositorio es una publicacion de codigo y configuracion, no de pesos: los archivos safetensors o .dsv4 aun no estan subidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream v2: MinGRU + 3x StateFlow Gated DeltaNet, densa, sin atencion, sin MoE, sin softmax |
| Parametros totales | 1.394.181 (backbone); 1.413.692 con cabeza BiDIV de etapa 2 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y mixta Q4_0/Q8_0 (formato .dsv4) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / .dsv4 (pesos no publicados aun); configuracion y codigo PyTorch en el repo |

## Arquitectura y entrenamiento

El modelo se organiza en 4 capas fisicas con 2 BiLoop, lo que da 8 capas efectivas con RMSNorm tipo sandwich y escalado residual por bucle. Los componentes centrales son un MinGRU en la capa 0 como ancla suave, tres capas StateFlow que transportan el estado matricial entre capas en una sola pasada, un FWHT-ConvGate (transformada de Walsh-Hadamard de bloque 32 con rango 16 y kernel 5) y un DeltaFFN con SwiGLU denso de dimension 256 modulado por estado. La capa 0 incorpora ademas un engrama de bigramas con 3 funciones hash de dimension 1.024 x 16 x 3.

El entrenamiento se realizo integramente en PyTorch, segun el autor sin dependencias de frameworks externos, con 979,2 millones de tokens en la etapa 1 mas autodestilacion BiLoop, seguido de una etapa 2 de destilacion BiDIV con 432.000 elementos. El tokenizador es un BPE japones de 16.384 entradas con cobertura de un solo token del 100% para JIS Nivel 1 (2.965 caracteres), JIS Nivel 2 (3.390) y variantes Mozc/Kanken (787), con ByteFallback UTF-8 sin perdida. La innovacion principal es la eliminacion total de la cache KV y del softmax, sustituidos por transporte de estado matricial entre capas.

## Capacidades

- Generacion de texto autoregresiva sobre vocabulario japones, orientada a la conversion de lectura kana a kanji.
- Conversion IME con desambiguacion de homofonos y frases largas, gracias al estado recurrente de memoria constante.
- Manejo de caracteres JIS Nivel 1, JIS Nivel 2 y variantes Mozc/Kanken como tokens unicos.
- Fallback UTF-8 sin perdida para caracteres fuera del vocabulario.
- Inferencia en CPU pura en Rust con AVX-512, sin GPU ni cache KV.
- Modo de salida temprana (early-exit) para reducir latencia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multietapa.

## Casos de uso

- Conversion IME en escritorio: el modelo puede integrarse en un motor de entrada japones para convertir lecturas kana en kanji con latencias p50 de 1,18 ms en AJIMEE-200, adecuado para escritura interactiva sin percepcion de retardo.
- Teclados moviles y dispositivos edge: con un binario Q8_0 de 1,82 MB y estado recurrente de 64,25 KB, cabe en telefonos y equipos embebidos sin GPU ni memoria de cache KV.
- Correctores ortograficos y de variantes kanji: la cobertura completa de JIS Nivel 2 y variantes Kanken permite normalizar textos con caracteres poco frecuentes sin fragmentacion de tokens.
- Procesamiento por lotes de textos japoneses en servidores sin acelerador: al no requerir cache KV, el throughput por nucleo es predecible y el consumo de memoria es constante independientemente de la longitud de entrada.
- Sistemas de transcripcion a texto con posproceso: puede convertir la salida fonetica de un ASR japones en texto con kanji correctos en pipelines de subtitulado.
- Herramientas de accesibilidad: sustitucion de IME en entornos de bajos recursos donde no es viable ejecutar modelos de cientos de millones de parametros.
- Investigacion en arquitecturas sin atencion: sirve como referencia reproducible de StateFlow y DeltaNet a escala minima para experimentos academicos.

## Benchmarks y rendimiento

Resultados verificados en CPU Ryzen 9 9950X con Rust AVX-512, cuantizacion Q8_0 de 1,82 MB, comparados con el lattice de referencia:

| Suite | Lattice top-1 | Combu v4-1.4M (K=8, 4T) | Combu v4-1.4M (K=20, 4T) | Latencia p50 (K=8, 4T) |
|---|---:|---:|---:|---:|
| AJIMEE-200 (IME dificil) | 53,00% | 66,50% (+13,50 pt) | 69,50% (+16,50 pt) | 1,183 ms |
| DEV500 (conversion held-out) | 45,40% | 50,60% (+5,20 pt) | 51,00% (+5,60 pt) | 1,173 ms (p95 2,400 ms) |
| LREC-50 (clausulas largas) | 24,00% | 34,00% (+10,00 pt) | 36,00% (+12,00 pt) | 1,835 ms |
| Everyday-207 | 85,99% | 86,47% (+0,48 pt) | 86,47% (+0,48 pt) | 0,538 ms |
| Newwords-53 | 83,02% | 83,02% | 83,02% | 0,625 ms |
| JIS2-Kanken-Variants-60 | 60,00% | 60,00% | 61,67% (+1,67 pt) | 0,451 ms |

Con cuantizacion mixta Q4_0/Q8_0 (1,46 MB), AJIMEE-200 mantiene 66,50% en K=8 y 68,50% en K=20. No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no requiere GPU; el estado recurrente en FP32 ocupa 64,25 KB y el binario Q8_0 pesa 1,82 MB (1,46 MB en mixta Q4_0/Q8_0).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU pura con Rust y AVX-512.
- GPU de consumo: irrelevante para el caso de uso previsto; podria ejecutarse en cualquier GPU via transformers, pero no es el objetivo.
- Despliegue: runtime propio `combu-e2e` en Rust; tambien es cargable en `transformers` con `trust_remote_code=True` (solo configuracion y codigo, sin pesos publicados).
- Latencia: p50 de 0,451 a 1,835 ms segun suite; p95 de 2,400 ms en DEV500; modo early-exit de 1,059 ms en AJIMEE-200. Throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Combu v4-1.4M | 1,39 M | no disponible | StateFlow + MinGRU sin atencion, IME japones | Apache 2.0 | Codigo y config; pesos pendientes |
| Lattice convencional (referencia del autor) | no aplica | no disponible | Motor de lattice estadistico | no disponible | Referencia de comparacion en benchmarks |
| Modelos IME neuronales de gran tamano | cientos de M a miles de M | variable | Transformer con atencion | variable | Publicos, requieren GPU |

No se dispone de datos de otros modelos comparables de menos de 2 millones de parametros especializados en IME japones en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos entrenados no estan publicados; el repositorio solo contiene configuracion, codigo de modelado, tokenizador y prior de glifos.
- El modelo esta especializado exclusivamente en japones; no se documenta soporte multilingue.
- La longitud de contexto no se especifica, lo que impide planificar su uso en textos largos.
- Los benchmarks se han medido con un runtime propio en Rust y una maquina concreta (Ryzen 9 9950X); el rendimiento en `transformers` u otras plataformas puede diferir.
- Riesgo de alucinacion en conversiones fuera del dominio de entrenamiento (terminos tecnicos, nombres propios extranjeros, jerga reciente).
- No se documentan sesgos especificos, pero la cobertura lexica se limita a JIS y variantes Mozc/Kanken.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos impide evaluar el modelo en produccion.
- El uso de `trust_remote_code=True` implica ejecutar codigo del autor; conviene auditar `modeling_combu_v4.py` antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v4-1.4m
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos del modelo.
