# AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp

## Resumen

Qwen3.8-Flash-Next-AX8860-llama.cpp es una distribución de pesos y binarios preparada por AXERA-TECH (Axera Semiconductor, 0600.HK) para ejecutar el modelo Qwen3.8-Flash-Next de Qwen sobre la NPU del SoC AX8860 mediante un fork de llama.cpp con backend ggml-axera. No es un modelo nuevo: es una conversión a GGUF en FP8 del modelo base, acompañada de kernels compilados para la NPU, los pesos que residen en la NPU y scripts de arranque y benchmark. El repositorio ocupa 204 GB y contiene cuatro shards de pesos de 129 GB en total, un codificador visual de 908 MB y los ficheros de pesos de la NPU (72,5 GB y 1,2 GB).

El modelo base es un transformer disperso de tipo MoE con 48 capas, 512 expertos y 10 expertos activos por token, con atención lineal (GDN) en parte de las capas y una tabla de embeddings n-gram de aproximadamente 50 GB que permanece en el GGUF y se lee de disco bajo demanda. Acepta entrada de texto e imagen y expone un servidor compatible con la API de OpenAI. La ventana de contexto llega hasta 262.144 tokens, aunque el script de arranque usa 32.768 por defecto.

Su relevancia es fundamentalmente de despliegue en el borde: demuestra que un MoE de este tamaño puede servirse en un SoC con 128 GB de memoria a velocidades de decodificación de 21-25 tokens/s, con procesamiento de prompt de 586-1.031 tokens/s según longitud. La contrapartida es que solo el fork propietario de llama.cpp incluido carga esta arquitectura y que el rendimiento no es determinista bit a bit entre ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (GDN) en parte de las capas; 48 capas, 512 expertos, 10 activos por token |
| Parametros totales | 179.551.100.544 (dato de safetensors del modelo base) |
| Parametros activos | no disponible (la model card indica 10 expertos activos por token, sin cifra de parámetros activos) |
| Longitud de contexto | Hasta 262.144 tokens; por defecto 32.768 en `run.sh` |
| Tipos de cuantizacion | FP8 en los pesos del GGUF; NVFP4 en las proyecciones de atención lineal (GDN) en la NPU; codificador visual en BF16 |
| Idiomas soportados | no disponible (se verifica chino e inglés en las pruebas de la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (4 shards FP8, 129 GB), GGUF BF16 para el codificador visual, binarios propietarios de pesos NPU (`qwen4exp-banks.bin`, `qwen4exp-gdn-nvfp4.bin`) |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 48 capas con 512 expertos y enrutamiento de 10 expertos por token, combinado con atención lineal del tipo GDN en determinadas capas. El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde a la model card original de Qwen/Qwen3.8-Flash-Next, no incluida en la información disponible. El modelo acepta texto e imagen, lo que implica un codificador visual separado que aquí se distribuye como `mmproj-qwen3.8-flash-next-bf16.gguf` en BF16.

La innovación técnica relevante está en el lado del despliegue, no en el entrenamiento. En la NPU, las proyecciones de atención lineal se cuantizan a NVFP4 y el resto de pesos a FP8, servidos desde dos ficheros de pesos residentes (72,5 GB y 1,2 GB). La tabla de embeddings n-gram, de unos 50 GB, no se carga en la NPU: permanece en el GGUF y se lee de disco bajo demanda, de modo que la primera pasada sobre un texto es más lenta que las siguientes. Un único conjunto de kernels cubre todas las longitudes de contexto, y el KV cache se reserva según el valor de `-c` solicitado. El servidor arranca con razonamiento desactivado por defecto y ocupa los cuatro núcleos de la NPU con `-np 1`.

## Capacidades

- Generación de texto y continuación de texto, verificada en las pruebas del autor.
- Generación de código, verificada en las pruebas del autor.
- Entrada de imagen: descripción de imágenes mediante el codificador visual BF16 incluido (se valida con una imagen de autobús eléctrico EMT Madrid).
- Conversación multi-turno con memoria de contexto en el servidor compatible con OpenAI.
- Recuperación en contexto largo (needle in a haystack) hasta 200.000 tokens, con acierto en todos los casos probados.
- Multilingüe: se verifica chino e inglés; el resto de idiomas no está documentado.
- Modo de razonamiento disponible pero desactivado por defecto en el servidor (`--reasoning off`); no se detalla el mecanismo de etiquetas think.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.

## Casos de uso

- Inferencia en el borde sin GPU dedicada: el modelo se ejecuta íntegramente en la NPU de un SoC AX8860 con 128 GB, lo que permite desplegar un MoE de 179.000 millones de parámetros en un equipo de bajo consumo sin servidor GPU.
- Procesamiento de documentos largos en local: con contexto de hasta 262.144 tokens y recuperación verificada a 200.000 tokens, es adecuado para resumir o consultar expedientes, contratos o informes extensos sin salir del dispositivo.
- Asistente conversacional con imagen: el codificador visual y el servidor compatible con OpenAI permiten construir interfaces de chat que acepten capturas o fotografías, por ejemplo para soporte técnico de campo.
- Generación de código en estaciones de trabajo aisladas: la generación de código verificada y el servidor local permiten integrar el modelo en entornos sin conectividad, con la API de OpenAI como interfaz.
- Automatización de atención al cliente multi-turno: el servidor mantiene memoria de conversación y procesa prompts largos a 586-1.031 tokens/s, suficiente para inyectar base de conocimiento en el prompt.
- Análisis de imágenes en inspección o logística: la descripción de imágenes funciona de forma correcta según el autor, lo que habilita tareas de etiquetado o verificación visual en el dispositivo.
- Evaluación e integración de llama.cpp en hardware NPU: el repositorio incluye binarios, kernels y scripts de benchmark reproducibles (`bench.sh`), útil para equipos que validen el backend ggml-axera antes de adoptarlo.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor en AX8860 (128 GB, SDK V0.9.0), generando 128 tokens:

| Prompt (tokens) | Contexto `-c` | Tiempo de prompt | Decodificación (tokens/s) |
|---|---:|---:|---:|
| 5 | por defecto | 0,31 s | no medido |
| 47 | por defecto | 0,54 s | no medido |
| 1.963 | por defecto | 1,82 s | 23,3 |
| 3.908 | por defecto | 3,82 s | 23,3 |
| 7.816 | por defecto | 7,58 s | 23,3 |
| 13.804 | 16.384 | 17,8 s (~775 tokens/s) | 23,3 |
| 30.720 | 32.768 | 36,9 s (~832 tokens/s) | 23,2 |
| 60.122 | 65.536 | 82,0 s (~734 tokens/s) | 22,7 |
| 200.268 | 262.144 | 341 s (~586 tokens/s) | 21,8 |

Calidad: perplejidad en chino sobre un conjunto interno de 13,20 en la placa frente a 12,72 de la referencia en CPU con pesos BF16 (`-c 256 --chunks 3`), y 11,16 frente a 10,60 (`-c 512 --chunks 3`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: SoC Axera AX8860 en su variante de 128 GB de memoria; los pesos del lado NPU ocupan unos 74 GB de forma residente.
- Almacenamiento: se recomienda NVMe para los ficheros del modelo; el repositorio completo son 204 GB y la tabla de embeddings n-gram (~50 GB) se lee de disco bajo demanda.
- VRAM: no aplica; el cálculo se ejecuta en la NPU. Memoria del sistema: 128 GB en la placa.
- GPU: no se soportan GPU en este paquete; el fork incluido está orientado a la NPU AX8860. El modelo base en BF16 puede ejecutarse en CPU como referencia, pero no se documentan requisitos.
- Cabe en GPU de consumo: no disponible para este paquete; los 179.551 millones de parámetros en FP8 (129 GB) exceden la memoria de cualquier GPU de consumo actual.
- Despliegue: scripts `run.sh` (texto, imagen, chat, servidor), `bench.sh` y binarios de llama.cpp del fork `ZHEQIUSHUI/llama.cpp` rama `wip/q38fn-r28` en el commit `042b01277`. No es compatible con llama.cpp upstream, vLLM, Ollama ni TGI.
- Rendimiento: 23,3 tokens/s de decodificación en contextos cortos y 21,8 tokens/s a 200.000 tokens; procesamiento de prompt entre 586 y 1.031 tokens/s según longitud. La decodificación se mantiene prácticamente plana con el contexto; el coste por token de prompt crece con el historial.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| Qwen3.8-Flash-Next (base) | 179.551.100.544 | no disponible en esta ficha | no disponible | Pesos originales de Qwen; requiere infraestructura GPU |
| Qwen3.8-Flash-Next-AX8860-llama.cpp (esta ficha) | 179.551.100.544 | 262.144 | no disponible | Exclusivo AX8860 con fork de llama.cpp |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento fiable.

## Limitaciones y advertencias

- Dependencia de un fork: solo el fork `ZHEQIUSHUI/llama.cpp` (rama `wip/q38fn-r28`, commit `042b01277`) carga este GGUF; llama.cpp upstream no soporta la arquitectura.
- No determinismo: la salida en la placa no es determinista bit a bit entre ejecuciones; la misma petición repetida puede continuar de forma distinta incluso con `temperature 0`. Es un problema serio para pipelines que exijan reproducibilidad.
- Latencia en primera pasada: la tabla de embeddings n-gram (~50 GB) se lee de disco bajo demanda, por lo que el primer procesamiento de un texto es más lento que los siguientes.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen3.8-Flash-Next y la del fork de llama.cpp por separado.
- Idiomas: solo se verifica chino e inglés; el comportamiento en castellano no está documentado.
- Calidad: la perplejidad en la placa es ligeramente superior a la referencia en CPU con BF16 (13,20 frente a 12,72 y 11,16 frente a 10,60), lo que indica una degradación medible por la cuantización FP8/NVFP4.
- Sesgos y alucinaciones: no se documentan análisis específicos; aplican los riesgos habituales del modelo base, no evaluados en esta ficha.
- Uso de recursos: la NPU queda ocupada en exclusiva (4 núcleos, `-np 1`), lo que impide compartir el acelerador con otras cargas.
- Razonamiento desactivado por defecto en el servidor; hay que activarlo explícitamente si se necesita.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.8-Flash-Next-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp: https://github.com/ZHEQIUSHUI/llama.cpp (rama `wip/q38fn-r28`, commit `042b01277`)
- Axera Semiconductor, sobre la empresa: https://www.axera-tech.com/en/about
- Axera Semiconductor, sitio corporativo: https://axera-tech.com/en
