# AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1

## Resumen

NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1 es un artefacto de investigación publicado por AMAImedia (fundada por Ilia Bolotnikov) como parte de su plataforma de automatización de doblaje multilingüe NOESIS, bajo el marco DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators). Se deriva del modelo base inclusionAI/Ling-3.2-air, un modelo de arquitectura MoE con 124B parámetros totales y 5,5B parámetros activos, y se distribuye como un contenedor portable de inferencia en CPU, no como un modelo estándar de Hugging Face.

El artefacto tiene un tamaño de 53 474 530 227 bytes (53,47 GB / 49,80 GiB) y un SHA-256 documentado (d31df6ce6957b82d1ffe5658c77a63fe4581d4c6c61099d6addf7bd3969ab6f1). No es un fichero GGUF ni safetensors, y `from_pretrained` no puede leerlo: se ejecuta mediante un lanzador portable de CPU y un motor en C propio, con un runtime Python 3.12 embebido. La relevancia actual radica en que propone un formato de distribución autocontenido para modelos MoE grandes en hardware sin GPU, con requisitos de memoria y límites explícitamente documentados.

El modelo soporta 30 idiomas declarados en la model card (entre ellos chino, inglés, ruso, vietnamita, japonés, hindi, español, francés, alemán, portugués, italiano, árabe, coreano, tailandés, indonesio, malayo, bengalí, turco, polaco, ucraniano, neerlandés, checo, sueco, rumano, griego, hebreo, persa, urdu, kazajo y uzbeco) y se publica bajo licencia MIT, aunque la propia documentación advierte que el release no concede permiso para publicar derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de inclusionAI/Ling-3.2-air (transformer con mezcla de expertos) |
| Parametros totales | 124B (según nomenclatura del nombre del modelo) |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el artefacto es un contenedor propietario de 53,47 GB, no un formato de cuantización estándar) |
| Idiomas soportados | 30 idiomas: zh, en, ru, vi, ja, hi, es, fr, de, pt, it, ar, ko, th, id, ms, bn, tr, pl, uk, nl, cs, sv, ro, el, he, fa, ur, kk, uz |
| Licencia | MIT (con advertencia del autor de que el release no concede permiso para publicar) |
| Formato de pesos | Contenedor portable propietario `NOESIS-...-fixed-v2.alpha4` (no GGUF, no safetensors); repo de 77,0 GB en total |

## Arquitectura y entrenamiento

El modelo se construye sobre inclusionAI/Ling-3.2-air, un transformer con mezcla de expertos (MoE) de 124B parámetros totales y 5,5B activos por token. AMAImedia no documenta en la model card el proceso de entrenamiento propio: no se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o ajuste supervisado. El nombre del artefacto (ALPHA4-A4P2-A4R1) sugiere una jerarquía de adaptadores o revisiones internas, y la model card menciona una "r16 adapter update" fechada el 2026-12-04, pero sin detallar su naturaleza técnica.

La innovación destacable no está en la arquitectura del modelo sino en el formato de distribución: un contenedor único que incluye el artefacto de pesos, un lanzador portable de CPU (`run_model_portable.sh`), un runtime Python 3.12 embebido, fuentes y binarios del motor en C, un adaptador HTTP compatible con OpenAI y una interfaz de chat multiplataforma. El motor en C se compila con `-mavx2 -mavxvnni -mf16c -mfma` y el lanzador desactiva explícitamente CUDA (`CUDA_VISIBLE_DEVICES=''`, `GGML_CUDA=0`), por lo que la inferencia es exclusivamente en CPU x86-64 con AVX2.

## Capacidades

- Generación de texto multilingüe en 30 idiomas, con especial cobertura de lenguas europeas, asiáticas y de Oriente Medio.
- Razonamiento y generación de código heredados del modelo base Ling-3.2-air (no verificados de forma independiente en este artefacto).
- Inferencia en CPU sin GPU, mediante motor en C con AVX2 y ruta Python portable.
- Servidor HTTP opcional compatible con la API de OpenAI, lo que permite integrarlo con clientes que esperan ese formato.
- Interfaz de chat multiplataforma (Linux, Windows, macOS) a través del servidor de chat en Python de la biblioteca estándar incluido en `chat_crossplatform_20261204/`.
- Orientación declarada a automatización de doblaje multilingüe dentro de la plataforma NOESIS.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Doblaje automatizado multilingüe: el modelo se publica como parte de la plataforma NOESIS de doblaje, por lo que su caso de uso principal declarado es la generación y adaptación de texto para pistas de doblaje en los 30 idiomas soportados.
- Inferencia en servidores sin GPU: el artefacto está diseñado para ejecutarse en CPU x86-64 con AVX2 y unos 62 GiB de RAM, lo que permite desplegar un MoE de 124B en máquinas sin acelerador, útil en entornos con restricciones de hardware.
- Evaluación de investigación de formatos portables: sirve como referencia para estudiar contenedores autocontenidos de modelos grandes, con informes JSON de verificación y SHA-256 documentado.
- Integración con clientes OpenAI: el adaptador HTTP compatible permite conectar herramientas existentes que hablan el protocolo de OpenAI sin modificar el cliente.
- Procesamiento de texto multilingüe por lotes: la cobertura de 30 idiomas lo hace adecuado para pipelines de traducción, transcripción o normalización de texto en entornos Linux.
- Demostraciones y prototipos de chat local: la interfaz de chat multiplataforma incluida permite probar el modelo en Windows o macOS sin GPU, aunque la inferencia real requiere el motor Linux/x86-64.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmark (`NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1_benchmark.png`) pero no se proporcionan los valores numéricos en el texto disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. El lanzador desactiva CUDA y los backends MLX/CUDA no están compilados.
- RAM: aproximadamente 62 GiB para mantener el contenedor respaldado por fichero y las cachés. La ruta Python documentada alcanzó un pico cercano a 1,9 GiB RSS; la ruta de caché nativa necesita unos 28-30 GiB más un fichero arena de 52 GiB.
- Disco: unos 54 GB para el artefacto de 53,47 GB (el límite formal es ≤ 55 000 000 000 B). Se necesitan unos 52 GiB adicionales solo si se reconstruye la caché nativa.
- CPU: x86-64 con AVX2; el motor en C usa `-mavx2 -mavxvnni -mf16c -mfma`.
- Sistema operativo: Linux x86-64 con glibc y enlazador dinámico `/lib64/ld-linux-x86-64.so.2` es la plataforma probada. Windows y macOS solo se soportan para la interfaz de chat.
- GPU recomendadas: ninguna; no cabe ni se beneficia de GPU consumer (RTX 4090, etc.) porque el motor no compila backend CUDA.
- Opciones de despliegue: lanzador portable `run_model_portable.sh`, motor en C nativo, ruta Python embebida y servidor HTTP compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato no es GGUF ni safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NOESIS-Ling3.2-124B-A5.5B (este) | 124B / 5,5B | no disponible | MIT | Contenedor propietario | Hugging Face (35 descargas) |
| inclusionAI/Ling-3.2-air (base) | 124B / 5,5B | no disponible | no disponible | Pesos estándar | Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este artefacto y el modelo base ni con otras alternativas, por lo que la comparación se limita a parámetros y formato de distribución.

## Limitaciones y advertencias

- El artefacto no es un modelo estándar: no es GGUF ni safetensors y `from_pretrained` no puede cargarlo; requiere el lanzador y el motor incluidos.
- No es un asistente de chat terminado; la propia model card lo describe como artefacto de investigación y no como sustituto directo de runtimes locales convencionales.
- La licencia MIT se declara en los metadatos, pero el autor advierte que el release "no concede licencia ni permiso para publicar", lo que genera ambigüedad para uso comercial y redistribución.
- Solo se prueba en Linux x86-64; el motor en C y `run_model_portable.sh` no funcionan en Windows ni macOS, que solo soportan la interfaz de chat.
- Requiere unos 62 GiB de RAM, lo que excluye la mayoría de equipos de consumo.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de contexto o idioma más allá de la lista de lenguas soportadas.
- No hay datos de benchmarks verificables ni de latencia o throughput.
- El modelo base Ling-3.2-air no documenta en esta ficha su proceso de entrenamiento ni su licencia original, lo que impide evaluar restricciones heredadas.
- El repositorio tiene 77,0 GB y solo 35 descargas, con nula tracción comunitaria (0 likes), lo que limita la validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1
- GitHub: https://github.com/aMAImedia/NOESIS-Ling3.2-124B-A5.5B-ALPHA4-A4P2-A4R1
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Organización: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
