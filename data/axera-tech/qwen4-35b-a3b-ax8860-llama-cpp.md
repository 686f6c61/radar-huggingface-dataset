# AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp

## Resumen

Qwen4-35B-A3B-AX8860-llama.cpp es un paquete de despliegue publicado por AXERA-TECH que permite ejecutar el modelo Qwen4-35B-A3B (desarrollado por el equipo Qwen de Alibaba) sobre la NPU Axera AX8860 mediante una bifurcación propia de llama.cpp con kernels ggml-axera. No es un modelo nuevo, sino una distribución optimizada del modelo base: incluye pesos en formato GGUF con cuantización NVFP4 para los expertos, el codificador visual, los binarios de placa y los kernels de NPU necesarios para inferencia local en hardware embebido.

El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos y 8 activos por token, capacidades multimodales (texto e imagen) y una ventana de contexto que el paquete lleva hasta 262.144 tokens. La distribución incorpora decodificación especulativa mediante la cabeza MTP (Multi-Token Prediction) del propio modelo, que en las pruebas del autor multiplica el throughput entre 1,25 y 1,62 veces según el dominio.

Su relevancia radica en que demuestra que un MoE de gran tamaño puede servirse en una NPU de borde con velocidades de decodificación de 43 a 75 tokens/s y prefill de hasta 2.615 tokens/s, con una API compatible con OpenAI y soporte de imágenes. El paquete está pensado para integradores que despliegan modelos en dispositivos AX8860, no para uso general en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (GDN) y atención dispersa; multimodal texto+imagen; cabeza MTP para decodificación especulativa |
| Parametros totales | 56.376.731.520 (según safetensors del modelo base) |
| Parametros activos | 8 de 256 expertos por token (el nombre comercial indica ~3B activos; no confirmado en la información) |
| Longitud de contexto | Hasta 262.144 tokens (configurable con `-c`; por defecto 32.768 en `run.sh`) |
| Tipos de cuantizacion | Expertos NVFP4 con tensores `.scale`; resto BF16 en GGUF; en NPU, expertos y proyecciones GDN en NVFP4 y resto en FP8 |
| Idiomas soportados | No disponible (la model card menciona inglés, chino, código y matemáticas en benchmarks) |
| Licencia | No disponible |
| Formato de pesos | GGUF (`Qwen4-35B-A3B-NVFP4.gguf` de 47,3 GB; `mmproj-qwen4-35b-a3b-bf16.gguf` de 903 MB) más binarios NPU (`qwen4exp-banks.bin` 19,5 GB, `qwen4exp-gdn-nvfp4.bin` 566 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos y enrutamiento de 8 activos por token, combinado con capas de atención lineal (denominadas GDN en la documentación) y atención dispersa. La cabeza MTP integrada permite generar borradores de 2 tokens adicionales por paso que el modelo principal verifica en bloque de 3 posiciones, lo que constituye la base de la decodificación especulativa activada con `--spec-type draft-mtp`. El paquete incluye además un codificador visual separado en BF16 para entrada de imágenes.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La distribución de AXERA-TECH se limita a la conversión y optimización para la NPU AX8860: cuantiza los expertos a NVFP4, mantiene el resto en FP8 en la NPU y publica kernels propios. La carga correcta del GGUF requiere esta bifurcación de llama.cpp; la versión upstream no soporta los tensores NVFP4 con `.scale`.

## Capacidades

- Generación de texto conversacional multi-turno con reutilización de caché KV.
- Entrada multimodal: descripción y razonamiento sobre imágenes mediante el codificador visual incluido.
- Razonamiento matemático y generación de código, con tasas de aceptación MTP del 82 % y 92 % respectivamente en las pruebas del autor.
- Soporte multilingüe al menos para inglés y chino, con rendimiento medido en ambos idiomas.
- Servidor compatible con la API de OpenAI, apto para integración con clientes existentes.
- Decodificación especulativa con la cabeza MTP (solo en `llama-server`).
- Modo de razonamiento configurable: el servidor arranca con `--reasoning off` por defecto.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el servidor compatible con OpenAI permite desplegar chat multi-turno con caché reutilizada sobre una NPU AX8860, sin depender de la nube.
- Análisis de imágenes en campo: con el codificador visual incluido se pueden describir o interpretar imágenes localmente en entornos con conectividad limitada.
- Generación de código asistida en estaciones de trabajo aisladas: la tasa de aceptación MTP del 92 % en código y los 75 tokens/s convierten al modelo en candidato para autocompletado y revisión de código en local.
- Procesamiento de documentos largos: la ventana de hasta 262.144 tokens permite resumir o extraer información de expedientes extensos, con un coste de KV de aproximadamente 5,2 GiB en el máximo.
- Razonamiento matemático y resolución de problemas: los 70 tokens/s con MTP en matemáticas lo hacen viable para tutoría o verificación de cálculos en entornos educativos.
- Servicio interno de inferencia para equipos de desarrollo: al exponer una API compatible con OpenAI, se puede integrar como backend en herramientas ya existentes sin adaptadores.
- Evaluación de modelos en hardware embebido: el paquete incluye `bench.sh` y prompts de referencia para reproducir las métricas de rendimiento en un AX8860 concreto.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AX8860 (mediana de 3 ejecuciones, `bench.sh`):

| Prompt | Tokens de prompt | Tiempo de prompt | Prefill (tokens/s) | Decode (tokens/s) |
|---|---:|---:|---:|---:|
| Corto | 5 | 0,17 s | — | 46,9 |
| 4k | 3.908 | 1,49 s | 2.615 | 43,6 |
| 8k | 7.816 | 3,12 s | 2.508 | 43,1 |
| 32k | 30.936 | 15,78 s | 1.960 | 42,4 |

Efecto de MTP en servidor (`-c 8192`, temperature 0):

| Escenario | Sin MTP (tokens/s) | Con MTP (tokens/s) | Aceleración | Aceptación |
|---|---:|---:|---:|---:|
| Inglés | 45,9 | 57,3 | 1,25× | 58 % |
| Código | 46,3 | 75,0 | 1,62× | 92 % |
| Chino | 46,4 | 75,2 | 1,62× | 92 % |
| Matemáticas | 45,6 | 70,0 | 1,53× | 82 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: NPU Axera AX8860, verificado con SDK V0.9.0. No se contempla ejecución en GPU convencional con este paquete.
- Memoria NPU: el KV de atención dispersa ocupa aproximadamente 5,2 MiB por cada 256 tokens (0,65 GiB a 32.768 tokens; 5,2 GiB a 262.144).
- Memoria adicional con MTP activo: aproximadamente 1 GiB extra de NPU.
- Almacenamiento: el repositorio ocupa 70,8 GB; los pesos NPU suman unos 20 GB adicionales a los 47,3 GB del GGUF.
- Uso de núcleos: el runtime ocupa los 4 núcleos NPU en exclusiva; el servidor se ejecuta con `-np 1`.
- Tiempo de carga inicial: aproximadamente 30 segundos.
- Despliegue: scripts `run.sh` (texto, imagen, chat, servidor) y `bench.sh`; opciones `MTP=1` y `CTX` para activar decodificación especulativa y ajustar contexto.
- Throughput: decodificación de 42 a 47 tokens/s sin MTP y hasta 75,2 tokens/s con MTP; prefill de 1.960 a 2.615 tokens/s.
- No cabe en GPU de consumo: requiere el hardware AX8860 específico.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,4 B totales, 8/256 expertos activos | No disponible | No disponible | GPU/NPU genérica | Modelo original de Qwen; esta ficha cubre su distribución para AX8860 |
| Qwen4-35B-A3B-AX8860-llama.cpp | 56,4 B totales, 8/256 expertos activos | 262.144 | No disponible | AX8860 | Paquete NVFP4 con kernels NPU y MTP |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de modelos comparables en la información proporcionada |

No hay datos de benchmarks de calidad que permitan una comparación justa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Dependencia de hardware: solo funciona en AX8860; no es desplegable en GPU comerciales con este paquete.
- Compatibilidad de formato: el GGUF con expertos NVFP4 y tensores `.scale` solo lo carga la bifurcación de llama.cpp de AXERA-TECH; la versión upstream falla.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar la licencia del modelo base Qwen4-35B-A3B y la del propio paquete.
- Idiomas: solo se documentan inglés y chino en las pruebas; el comportamiento en castellano no está verificado.
- MTP no determinista: con MTP activo, la salida no es idéntica token a token a la de MTP desactivado, incluso con temperature 0.
- MTP solo en `llama-server`: `llama-completion` y `llama-mtmd-cli` no lo soportan.
- Latencia de prefill dependiente de la caché de páginas: las primeras ejecuciones tras el arranque son más lentas hasta que la tabla de embeddings n-gram está en la caché del sistema.
- Contexto largo costoso: el tiempo de prefill por token crece con el historial, aunque la decodificación se mantiene estable.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; al ser un modelo conversacional, persiste el riesgo habitual.
- Sesgos: no se publica información sobre sesgos conocidos del modelo base.
- Sin soporte documentado de tool calling ni agentes multi-paso, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen4-35B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
