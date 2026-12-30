# artik777/Muse-Glimmer-1.5-30B-DERISKED-MGQ-M5-Ultra

## Resumen

Muse-Glimmer-1.5-30B-DERISKED-MGQ-M5-Ultra es una redistribucion cuantizada del modelo Muse-Glimmer 1.5 30B en su variante DERISKED, publicada por el usuario artik777. El modelo original procede de meta-models (Muse-Glimmer-1.5-30B y su asistente Muse-Glimmer-1.5-30B-assistant) y pasa por un proceso de abliteration denominado DERISKED a cargo de Blackfrost-Research antes de ser cuantizado. El resultado son dos perfiles de pesos nativos para Apple Silicon: MGQ4v4-GPTQ (16,20 GiB) y MGQ8 (27,84 GiB), acompanados de un drafter especulativo DFlash-2 de 5 capas (1,44 GiB).

La relevancia del artefacto es de infraestructura: no es un modelo nuevo con entrenamiento propio, sino un paquete de pesos optimizado exclusivamente para el motor glimmer_metal en C++20/Obj-C++ con Metal 4.0 NAX, orientado a Mac Studio M5 Ultra (80 nucleos de GPU, 256 GiB de memoria unificada). El autor declara cifras agregadas de prefill de 3.071 tok/s a 8K, 430,5 tok/s con concurrencia 1 y 1.453,4 tok/s con concurrencia 8 para el perfil de 4 bits, junto con una fidelidad frente a BF16 del 97,42 % (4 bits) y del 99,93 % (8 bits) medidas con su propia herramienta de verificacion.

Las etiquetas del repositorio indican texto generativo, conversacional y multilingue (ingles, ruso, multilingual), con licencia Apache 2.0. No hay informacion publicada sobre el numero de parametros activos, la arquitectura interna del modelo base ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el modelo base; el paquete emplea GPTQ con transformada RHT-512 y cuantizacion MGQ (MGQ_I4_H512 / MGQ_I8_H512) mas un drafter especulativo DFlash-2 de 5 capas |
| Parametros totales | 30B (segun el nombre del modelo); el modelo generativo cuenta con el drafter DFlash-2 y su tamano no se detalla |
| Parametros activos | No disponible |
| Longitud de contexto | Al menos 32.768 tokens (valor usado en el servidor de ejemplo); se reportan pruebas de recuperacion exacta a 16K y tasas de prefill a 16K |
| Tipos de cuantizacion | MGQ4v4-GPTQ (16,20 GiB, cuantizacion int4 con RHT-512 y GPTQ con Hessian en bloques de 128, con K/V/LM_head en int8) y MGQ8 (27,84 GiB, int8 puro con RHT-512, W8A8); drafter en MGQ_I4_H512 |
| Idiomas soportados | Ingles, ruso, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propio `.bin` (MGQ) para el motor glimmer_metal; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base: no se especifica si Muse-Glimmer 1.5 emplea un transformer denso, mezcla de expertos o una arquitectura hibrida, ni el numero de capas o dimensiones de atencion. Lo que se describe con detalle es la capa de cuantizacion y el esquema de aceleracion. Los pesos se producen con GPTQ con Hessian en bloques de 128 sobre los tensores principales y una transformada rapida de Walsh-Hadamard aleatorizada en bloques de 512 (RHT-512), mientras que las matrices K, V y LM_head se mantienen en int8. La variante MGQ4v4 aplica cuantizacion de 4 bits a los pesos y de 8 bits a las activaciones, y MGQ8 mantiene W8A8 completo.

Sobre la base DERISKED de Blackfrost-Research, el README informa de que se modificaron 70 de 1436 tensores mediante un procedimiento denominado Curvature-Weighted DWM, con una divergencia KL de 0,0106 respecto al modelo original. Ademas se incorpora un drafter especulativo DFlash-2 de 5 capas cuantizado a 4 bits, que el motor utiliza para decodificacion especulativa con verificacion sin perdida por el modelo objetivo. No se aportan datos sobre el dataset de entrenamiento, el numero de tokens vistos ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo.
- Escritura de codigo en C, con verificacion declarada de compilacion real en C17 (clang -std=c17 -O2) y ejecucion de un buffer circular sin bloqueos generado por el modelo.
- Recuperacion de informacion en contextos extensos: se reporta un acierto exacto en una prueba de needle-in-a-haystack a 16K con KV en int8.
- Capacidad multilingue: ingles y ruso como idiomas declarados, mas la etiqueta multilingual.
- Decodificacion especulativa con el drafter DFlash-2, con paridad bit a bit declarada (64/64) frente a la decodificacion sin especulacion tanto en greedy como en muestreo.
- Servidor HTTP/SSE compatible con la API de OpenAI con micro-batching dinamico, hasta concurrencia 8.
- Modo sin rechazos por abliteration: el autor declara como criterio de calidad "Refused=False | Technical=True". Conviene tratarlo como una capacidad declarada por el autor y no como una garantia.
- No se documentan capacidades de vision, audio ni tool calling o function calling, aunque el templo de chat (chat_template.jinja) puede habilitar formatos de conversacion.

## Casos de uso

- Inferencia local en Mac Studio M5 Ultra: el paquete esta pensado para ejecutarse con el motor glimmer_metal sobre memoria unificada. Con 256 GiB de memoria, ambos perfiles caben holgadamente, y el perfil de 4 bits deja mas margen para KV cache a 32K.
- Asistente conversacional con contexto largo: el soporte de 32K tokens en el servidor y el rendimiento de prefill de 3.071 tok/s a 8K permiten mantener sesiones con historial extenso o documentos largos sin renunciar a la latencia.
- Generacion de codigo de sistemas: el ejemplo oficial produce un buffer circular sin bloqueos en C17 que compila y pasa aserciones en tiempo de ejecucion; el modelo puede integrarse en un flujo de generacion de codigo con compilacion automatica como filtro de calidad.
- Servicio interno compatible con OpenAI: el servidor embebido con API OpenAI permite sustituir llamadas a un backend remoto en herramientas que ya usan ese formato, manteniendo los datos en la maquina.
- Procesado de documentos con recuperacion: la prueba de needle-in-a-haystack a 16K sugiere utilidad para extraer datos de informes extensos en ingles o ruso, con la precaucion de validar el comportamiento en dominios concretos.
- Investigacion sobre cuantizacion: los dos perfiles y el drafter permiten medir de forma reproducible la perdida de calidad asociada a int4 e int8 frente a BF16, y evaluar el efecto de RHT-512 y GPTQ en la divergencia KL.
- Evaluacion de alineacion y abliteration: el paquete DERISKED puede servir para estudiar como afecta la modificacion de 70 tensores al comportamiento de rechazo frente a la calidad tecnica, siempre que el uso cumpla con la licencia y las politicas aplicables.

## Benchmarks y rendimiento

Los unicos numeros publicados son los de la verificacion interna del autor con su propia herramienta (tools/verify_quality.py). Corresponden a fidelidad frente a BF16 y rendimiento en el motor glimmer_metal sobre M5 Ultra, no a benchmarks academicos como MMLU o HumanEval.

| Metrica | MGQ4v4-GPTQ (16,20 GiB) | MGQ8 (27,84 GiB) |
|---|---:|---:|
| Fidelidad FP64 QuantMark | 97,42 % (KL 0,02611) | 99,93 % (KL 0,00070) |
| Top-1 de oracle BF16 | 32/32 | 32/32 |
| Prefill 8K | 3.071,1 tok/s | 3.048,8 tok/s |
| Decodificacion C=1 | 430,5 tok/s (28,2 ms) | 303,3 tok/s (44,2 ms) |
| Decodificacion C=4 | 1.261,7 tok/s (40,4 ms) | 1.047,7 tok/s (54,1 ms) |
| Decodificacion C=8 | 1.453,4 tok/s (70,2 ms) | 1.220,6 tok/s (92,8 ms) |

Datos adicionales declarados: 99,3 % de la velocidad de prefill en 4 bits para el perfil int8; 2.931,6 tok/s de prefill a 16K para MGQ8; 209,1 TFLOPS de pico alcanzado segun el autor; mejora de KL de 2,16x frente a RTN sin calibrar (94,51 % a 97,42 %). No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Perfiles de menores requisitos: MGQ4v4-GPTQ con 16,20 GiB de peso y MGQ8 con 27,84 GiB. A ellos se suman el drafter de 1,44 GiB, el tokenizer y la KV cache (KV en int8).
- Equipo objetivo declarado: Apple Mac Studio M5 Ultra con GPU de 80 nucleos y 256 GiB de memoria unificada, sobre Metal 4.0 NAX. Ambos perfiles entran sin problema y el peso conjunto no supera los ~30 GiB.
- Otro hardware: no se documenta soporte para GPU NVIDIA, AMD, CPU x86 ni Apple Silicon de gama inferior. El binario de pesos MGQ es un formato propio del motor glimmer_metal, por lo que no es cargable con vLLM, llama.cpp, Ollama o TGI.
- Despliegue: motor C++20/Obj-C++ con dependencias nulas, compilado con `make -j`, y servidor HTTP/SSE compatible con OpenAI mediante `tools/glimmer_server.py`.
- Latencia y throughput declarados: 28,2 ms por token a concurrencia 1 con MGQ4v4; por debajo de 100 ms por lote a concurrencia 8 (70,2 ms en 4 bits, 92,8 ms en 8 bits); prefill de ~3.050-3.071 tok/s a 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DERISKED-MGQ-M5-Ultra | 30B | >=32K (usado en servidor) | Fidelidad 97,42 % / 99,93 % vs BF16; 430,5 tok/s C=1 | Apache 2.0 | Pesos MGQ para glimmer_metal, solo Apple Silicon M5 Ultra |
| Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED | 30B | No disponible | No disponible | No disponible | Base del cuantizado; pesos no MGQ |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | No disponible | Drafter original DFlash-2 de 5 capas |
| MGQ4v2 G128 / MGQ4v3 G256 (variantes del mismo autor) | 30B | No disponible | 96,06 % y 95,35 % de fidelidad | No disponible | No disponible |

La comparativa con modelos de la misma categoria y tamano (por ejemplo, otros 30B open weight) no esta disponible porque no se aportan datos de esos modelos ni benchmarks estandar que permitan contrastarlos.

## Limitaciones y advertencias

- El paquete solo es utilizable con el motor glimmer_metal sobre Metal 4.0 NAX; no es portable a CUDA, ROCm, CPU ni a otros formatos de inferencia convencionales.
- Las cifras de rendimiento y fidelidad las publica el propio autor con su herramienta y su hardware (M5 Ultra de 80 nucleos); no hay verificacion independiente.
- Los datos de arquitectura del modelo base (capas, atencion, si es MoE) no se aportan, lo que dificulta estimar la calidad fuera de los casos declarados.
- La variante DERISKED aplica abliteration: elimina los mecanismos de rechazo. Eso implica riesgo de generar contenido inapropiado, danino o legalmente problemático sin filtros, y responsabiliza al operador de cualquier moderacion adicional. Apache 2.0 no exime de obligaciones legales ni de las politicas de uso de las plataformas.
- Riesgo de alucinacion propio de un modelo de 30B cuantizado a 4 bits: el perfil MGQ4v4 pierde un 2,58 % de fidelidad frente a BF16 y KL de 0,02611, lo que se traduce en diferencias apreciables en tareas sensibles a precision.
- Idiomas declarados limitados a ingles, ruso y la etiqueta multilingual; no hay garantia de buen comportamiento en castellano.
- La recuperacion a 16K se ha probado con una unica aguja y un passkey; no hay resultados de evaluacion en contextos reales de 32K.
- Repositorio recien creado (mismo dia de publicacion), 0 descargas y 0 me gusta: no hay comunidad que haya validado el funcionamiento.
- La licencia del modelo base y del drafter no aparece detallada en la model card (el texto de creditos queda cortado); conviene verificar las condiciones de los repositorios de meta-models antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/artik777/Muse-Glimmer-1.5-30B-DERISKED-MGQ-M5-Ultra
- Modelo base DERISKED: https://huggingface.co/Blackfrost-Research/Muse-Glimmer-1.5-30B-DERISKED
- Drafter asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor de inferencia glimmer_metal: https://github.com/artik777/Muse-Glimmer-1.5-30B-Mac-Studio-M5-Ultra
- Modelo original (referenciado en creditos): meta-models/Muse-Glimmer-1.5-30B (repositorio de Hugging Face, sin URL directa en la informacion disponible)
