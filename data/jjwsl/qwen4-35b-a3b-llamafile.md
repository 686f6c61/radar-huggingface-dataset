# jjwsl/qwen4-35b-a3b-llamafile

## Resumen

Qwen4-35B-A3B llamafile es una distribucion no oficial del modelo Qwen4-35B-A3B de Qwen (Alibaba), empaquetada como un unico ejecutable autocontenido para el motor llamafile. El autor, jjwsl, ha creado este bundle para resolver un problema concreto: la version estable de llamafile 0.10.7 no puede cargar el modelo porque no reconoce su pre-tokenizador (`unknown pre-tokenizer type: 'qwen4'`). Para solucionarlo, incorpora un motor parcheado que porta el soporte de Qwen4 desde llama.cpp (PR #33626).

El modelo base es un mixture-of-experts (MoE) de aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, lo que permite velocidades de inferencia utilizables en CPU. Soporta entrada de imagen y texto (pipeline image-text-to-text) e incluye un modo de razonamiento configurable con niveles xhigh, high, low y off. El contexto nativo del modelo es de 1.048.576 tokens, aunque el bundle usa 32.768 por defecto.

La relevancia de esta ficha radica en que ofrece una via de despliegue practica y portable (un solo archivo ejecutable) para un modelo MoE multimodal de ultima generacion, con licencia Apache-2.0 y sin dependencias de instalacion complejas. Es una solucion orientada a entornos Windows y Linux sobre x86-64 con AVX, con soporte de GPU via CUDA y Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, multimodal (texto e imagen) |
| Parametros totales | ~35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens nativos; 32.768 por defecto en el bundle |
| Tipos de cuantizacion | UD-Q4_K_M (unica incluida); proyector de imagen en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos archivos) empaquetados en un ejecutable llamafile; proyector de imagen GGUF F16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token y permite ejecucion viable en CPU. Incorpora capacidades multimodales mediante un proyector de imagen independiente (mmproj) que transforma las representaciones visuales al espacio del modelo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el motor parcheado: se parte de llamafile 0.10.7 y se aplica el commit 7261a46 del fork thejjw/llamafile, que porta el soporte de Qwen4 desde llama.cpp PR #33626. El bundle se empaqueta con `zipalign -j0` (almacenado y alineado a pagina), el mismo metodo que usa Mozilla. Los pesos provienen de unsloth/Qwen4-35B-A3B-GGUF (commit 85a51187) sin modificaciones. El ejecutable incluye los backends CUDA y Vulkan de Mozilla (0.10.7) y se compilo con cosmocc 4.0.2.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (niveles xhigh, high, low, off), activado por defecto en high.
- Entrada multimodal de imagen y texto: descripcion de imagenes, preguntas sobre contenido visual.
- Tool calling y salida con esquema JSON verificados en las pruebas del autor.
- Conversaciones multi-turno con gestion de contexto largo.
- API compatible con OpenAI y API de estilo Anthropic en modo servidor.
- Interfaz web integrada en http://localhost:8080 en modo servidor.
- Separacion del razonamiento en el campo `reasoning_content` de la API.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de escritorio: el bundle se ejecuta como un unico archivo en Windows o Linux sin instalacion, ideal para prototipos y demos sobre un portatil o estacion de trabajo con 40 GB de RAM.
- Analisis de imagenes en local: con el proyector F16 se pueden describir capturas, diagramas o documentos escaneados sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Automatizacion de agentes con tool calling: la API compatible con OpenAI permite integrar el modelo en frameworks de agentes que necesiten llamadas a funciones y salida JSON estructurada.
- Procesamiento de documentos largos: el contexto nativo de 1.048.576 tokens (limitado a 32K en el bundle por defecto) permite resumir o consultar expedientes extensos, aunque requiere ajustar `-c` y disponer de memoria suficiente.
- Chat de atencion al cliente autoalojado: el modo servidor con interfaz web y API permite desplegar un chatbot multi-turno en una maquina de oficina sin GPU dedicada, gracias a los 3B parametros activos.
- Generacion asistida de codigo y consultas tecnicas: el modo de razonamiento y la salida JSON lo hacen adecuado para pipelines que necesiten respuestas estructuradas y verificables.
- Experimentacion e investigacion: al ser un ejecutable reproducible con hashes SHA-256 publicados, sirve para comparar el comportamiento del modelo entre entornos y versiones del motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- RAM: aproximadamente 40 GB en total (RAM mas VRAM combinadas); los pesos se mapean en memoria desde el archivo.
- CPU: x86-64 con AVX; Windows 10/11 o Linux.
- GPU AMD: backend Vulkan con `--gpu vulkan -ngl 999 -ot per_layer_token_embd=CPU`; el driver de Windows limita un buffer a 2 GiB y la tabla n-gram de 11,5 GB permanece en RAM del sistema.
- GPU NVIDIA: `--gpu nvidia -ngl 999`; CUDA no probado en esta build.
- Consumer GPU: no se especifica un modelo concreto; el requisito practico es disponer de unos 40 GB entre RAM y VRAM, por lo que encaja en equipos con memoria unificada grande (probado en Ryzen AI MAX+ 395 con 128 GB).
- Despliegue: llamafile (bundle o motor `llamafile-qwen4.exe`), modo CLI, servidor web y API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor indica que los 3B parametros activos permiten velocidad utilizable en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (llamafile, esta ficha) | ~35B totales, ~3B activos | 1.048.576 nativo | Apache-2.0 | GGUF en ejecutable llamafile | Build no oficial con motor parcheado; multimodal |
| Qwen4-35B-A3B (original Qwen) | ~35B totales, ~3B activos | 1.048.576 nativo | Apache-2.0 | safetensors (presumible) | Modelo base oficial; requiere framework de inferencia estandar |
| unsloth/Qwen4-35B-A3B-GGUF | ~35B totales, ~3B activos | 1.048.576 nativo | Apache-2.0 | GGUF | Cuantizaciones UD; requiere llama.cpp con soporte Qwen4 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no esta hecha ni respaldada por Qwen ni por Mozilla; el soporte depende del fork del autor.
- La version estable de llamafile 0.10.7 falla con este modelo; es imprescindible usar el motor parcheado incluido.
- En Windows el bundle supera los 4 GB y no se puede ejecutar directamente; hay que invocarlo a traves de `llamafile-qwen4.exe` y pasar el primer GGUF tras `@`.
- En Windows las imagenes requieren extraer el proyector con `tar` y pasarlo con `--mmproj`.
- El bundle no incluye backend GPU interno; para GPU hay que usar el motor externo.
- En Vulkan aparece el aviso `fused top-k mask not supported, set to disabled` por falta de esa operacion en el backend.
- No probado: CUDA, ROCm, macOS, prediccion multi-token ni contexto superior a 32K.
- Los archivos son ejecutables y el escaner de Hugging Face puede marcarlos; conviene verificar los hashes SHA-256 antes de ejecutarlos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero al ser una redistribucion conviene conservar avisos de atribucion a Qwen y a los componentes de Mozilla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjwsl/qwen4-35b-a3b-llamafile
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fork del motor: https://github.com/thejjw/llamafile/tree/feat/qwen4-35b-a3b
- Commit del parche: https://github.com/thejjw/llamafile/commit/7261a4622031447f705ec000a7e620f3d4c5cfce
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- Repositorio llamafile: https://github.com/mozilla-ai/llamafile
- Documentacion de llamafile: https://docs.mozilla.ai/llamafile
- Backends de Mozilla: https://huggingface.co/mozilla-ai/llamafile_0.10
