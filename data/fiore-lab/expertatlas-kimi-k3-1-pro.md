# fiore-lab/ExpertAtlas-Kimi-K3.1-Pro

## Resumen

ExpertAtlas-Kimi-K3.1-Pro es un paquete de motor de inferencia desarrollado por Fiore-lab que permite ejecutar el modelo Kimi K3.1-Pro de Moonshot AI (1,56 TB en su version original) exclusivamente sobre NVIDIA DGX Spark. No es un modelo de pesos en si mismo, sino una capa de software y cuantizacion que adapta un modelo MoE de gran escala a flotas de 4, 8, 12 o 16 nodos mediante tecnicas de compresion EXL3 y MXFP4 con promocion ARQ.

El paquete incluye el motor de inferencia, un demonio Pendant para los nodos auxiliares, una API compatible con OpenAI con tool calls y salida estructurada JSON, soporte de entrada de imagen mediante el codificador MoonViT en C++/CUDA nativo, un panel de control con visualizacion en vivo del cambio de anchura de bits de los expertos, y una herramienta `pull-weights` que descarga y verifica los pesos por SHA256. Su relevancia radica en que hace viable la ejecucion de un modelo de 1,56 TB en hardware DGX Spark mediante cuantizacion agresiva de expertos, con modos de 4 a 16 nodos que equilibran precision y velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con codificador de vision MoonViT |
| Parametros totales | 1,56 TB en pesos originales (modelo base Kimi K3.1-Pro) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (1, 2, 3 y 5 bits), MXFP4, promocion ARQ R1 (3-bit) y R2 (4-bit) |
| Idiomas soportados | no disponibles (documentacion en ingles, japones y chino) |
| Licencia | Apache-2.0 para los archivos de Fiore-lab; Kimi K3.1-Pro License (Moonshot AI) para el modelo y los pesos derivados |
| Formato de pesos | EXL3, MXFP4; descarga mediante `pull-weights` con verificacion SHA256 |

## Arquitectura y entrenamiento

El modelo subyacente, Kimi K3.1-Pro de Moonshot AI, es una arquitectura MoE de gran escala (1,56 TB en su version publicada) que incluye un codificador de vision MoonViT para entrada de imagenes. ExpertAtlas no reentrena el modelo: redistribuye y cuantiza sus pesos para ejecutarlo en DGX Spark. Los expertos se almacenan en distintos niveles de precision segun el perfil de nodos: EXL3 1-bit con promocion ARQ 3/4-bit en 4 nodos, EXL3 2-bit con ARQ en 8 nodos, EXL3 3-bit y MXFP4 con intercambio en vivo en 12 nodos (8 TP + 4 Pendant), y MXFP4 original en 16 nodos (8 TP + 8 Pendant). Los no-expertos se sirven en EXL3 5-bit.

El paquete incorpora decodificacion especulativa mediante el modelo borrador DSpark de Inferact (desarrollado con el equipo speculators de Red Hat AI), activo en todos los perfiles. En el perfil de 4 nodos puede activarse una decodificacion de 2 pasadas de alta precision en vivo o por peticion. El motor, el demonio Pendant, la API, el panel, el lanzador y la herramienta de pesos son codigo propio de Fiore-lab con fuentes en GitHub.

## Capacidades

- Generacion de texto y razonamiento sobre un modelo MoE de escala 1,56 TB.
- Entrada de imagen mediante el codificador MoonViT en C++/CUDA nativo.
- API compatible con OpenAI con soporte de tool calls.
- Salida estructurada JSON schema, activada por defecto.
- Decodificacion especulativa con el modelo borrador DSpark.
- Decodificacion de 2 pasadas de alta precision (perfil de 4 nodos, activable en vivo o por peticion).
- Gestion dinamica de anchura de bits de expertos con visualizacion en vivo en el panel Expert Atlas.
- Despliegue en 4, 8, 12 o 16 nodos DGX Spark con un solo paquete.
- Instalacion y verificacion de pesos con `k31-install.sh pull-weights --profile tp4|tp8|tp8-pen4|tp8-pen8`.

## Casos de uso

- Inferencia de modelos de frontera en infraestructura DGX Spark: el paquete permite ejecutar Kimi K3.1-Pro (1,56 TB) en flotas de 4 a 16 nodos sin necesidad de GPUs de centro de datos como B300, con perfiles que ajustan precision frente a numero de nodos.
- Procesamiento multimodal de documentos: la entrada de imagen via MoonViT permite extraer informacion de documentos escaneados o capturas y generar resumenes o extracciones estructuradas mediante JSON schema activado por defecto.
- Pipelines de agentes con tool calling: la API compatible con OpenAI y el soporte de tool calls permiten integrar el modelo en frameworks de agentes existentes sin adaptadores personalizados.
- Servicio de generacion de texto con salida estructurada: el JSON schema por defecto facilita integrar el modelo en backends que requieren respuestas parseables para bases de datos o APIs internas.
- Evaluacion de cuantizacion en produccion: el panel Expert Atlas con visualizacion en vivo del cambio de anchura de bits permite monitorizar el intercambio de expertos entre EXL3 y MXFP4 en el perfil de 12 nodos.
- Investigacion sobre decodificacion especulativa: el modelo borrador DSpark y la decodificacion de 2 pasadas permiten medir el impacto de la aceleracion especulativa en calidad (KLD, Top-1) y velocidad (tok/s) sobre el modelo base.
- Despliegue en red switchless: el perfil de 4 nodos funciona con un anillo switchless o con un switch de 200G, util en entornos donde no hay infraestructura de interconexion dedicada.

## Benchmarks y rendimiento

Datos medidos en las flotas de Fiore-lab con no-expertos en EXL3 5-bit y DSpark activo:

| Metrica | 12 nodos | 8 nodos | 4 nodos |
|---|---:|---:|---:|
| Prefill | ~929 tok/s | 901–934 tok/s | 465–568 tok/s |
| Decode | 35,1–37,5 tok/s | 32,3–33,7 tok/s | 24–61 tok/s (1-pass), 13,5–17,7 tok/s (2-pass) |
| Assistant KLD (512 cuts) | 0,01501 | 0,03145 | 0,06596 |
| Assistant Top-1 (512 cuts) | 96,78 % | 94,43 % | 91,08 % |

Las dos ultimas filas comparan la salida con los logits FP32 del modelo original generados en 8x NVIDIA B300 sobre la ruta de prefill; menor KLD y mayor Top-1 indican mayor fidelidad. Como referencia, la tarjeta `E8-1.15bpw` reporta 0,07391 / 90,54 %. El perfil de 16 nodos no se midio de esta forma. La velocidad de decode depende del texto. Los datos brutos y las condiciones estan en el repositorio GitHub de benchmarks.

## Requisitos de hardware

- Exclusivo para NVIDIA DGX Spark. No se soportan otras plataformas.
- Flotas de 4, 8, 12 o 16 nodos DGX Spark segun el perfil elegido.
- Descarga de pesos por perfil: ~3,65 TB (tp4), ~3,31 TB (tp8), ~2,62 TB (tp8-pen4), ~1,60 TB (tp8-pen8).
- Memoria libre en ejecucion: aproximadamente 3–5 GB por nodo.
- Interconexion: switch de 200G para los nodos TP; cada Pendant se conecta directamente a un nodo TP. El perfil de 4 nodos puede funcionar como anillo switchless.
- Opciones de despliegue: paquete propio de Fiore-lab con API compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill 465–934 tok/s; decode 13,5–61 tok/s segun perfil y modo).

## Comparativa con modelos similares

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExpertAtlas-Kimi-K3.1-Pro | 1,56 TB (base) | no disponible | Prefill hasta ~934 tok/s; decode hasta 61 tok/s (1-pass, 4 nodos) | Apache-2.0 (paquete) + Kimi K3.1-Pro License (pesos) | GitHub Fiore-lab; pesos via Hugging Face |
| Kimi-K3.1-Pro (Moonshot AI) | 1,56 TB | no disponible | no disponible en la informacion proporcionada | Kimi K3.1-Pro License | Hugging Face moonshotai/Kimi-K3.1-Pro |
| Kimi-K3.1-Pro en 8x NVIDIA B300 | 1,56 TB | no disponible | Referencia FP32 para KLD/Top-1 | Kimi K3.1-Pro License | Infraestructura B300 |
| Kimi-K3.1-Pro-DSpark (Inferact) | Modelo borrador | no disponible | no disponible | no disponible | Hugging Face Inferact/Kimi-K3.1-Pro-DSpark |

## Limitaciones y advertencias

- Las entradas largas consumen tiempo considerable; la memoria libre es escasa (3–5 GB por nodo en ejecucion).
- Si un solo nodo cae, el motor completo se detiene.
- El repositorio de Hugging Face no contiene archivos: el paquete y los pesos se obtienen desde GitHub y mediante `pull-weights`.
- Las cuantizaciones EXL3 de 1 y 2 bits degradan la fidelidad frente al modelo original (KLD de 0,06596 en 4 nodos frente a 0,01501 en 12 nodos).
- El perfil de 16 nodos no se ha medido contra logits FP32 en la informacion disponible.
- El modelo base y los pesos derivados se rigen por la Kimi K3.1-Pro License de Moonshot AI, no por Apache-2.0; verificar terminos de uso comercial antes de produccion.
- Projecto independiente: no afiliado, patrocinado ni respaldado por Moonshot AI, NVIDIA, Inferact ni Red Hat.
- Kimi, NVIDIA, CUDA, DGX Spark y ConnectX son marcas registradas de sus respectivos titulares.
- El paquete solo funciona en DGX Spark; no es portable a otras GPUs.
- Riesgo de alucinacion y sesgos inherentes al modelo base: no se han publicado evaluaciones especificas en la informacion disponible.
- Idiomas soportados por el modelo: no disponibles en la informacion proporcionada (la documentacion del paquete existe en ingles, japones y chino).

## Enlaces

- Hugging Face (repositorio del paquete): https://huggingface.co/fiore-lab/ExpertAtlas-Kimi-K3.1-Pro
- Repositorio GitHub: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Ultima release: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/releases/latest
- Issues: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/issues
- Benchmarks: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/benchmarks/BENCHMARKS_en.md
- Modelo base Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo borrador DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- No-expertos EXL3 5-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Expertos EXL3 3-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Expertos EXL3 2-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit
- Expertos EXL3 1-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit
- Expertos ARQ R1 3-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit
- Expertos ARQ R2 4-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit
