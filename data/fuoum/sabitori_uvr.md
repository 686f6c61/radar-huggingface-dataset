# FuouM/Sabitori_UVR

## Resumen

Sabitori_UVR es una colección de exportaciones ONNX de los modelos de separación de fuentes de Ultimate Vocal Remover (UVR), publicada por el usuario FuouM para el proyecto Sabitori, una reescritura en Rust de UVR que ejecuta los modelos sobre ONNX Runtime (DirectML, WebGPU y CPU) replicando la numerica original de UVR. No es un modelo entrenado por el autor del repositorio: los pesos pertenecen a sus autores originales (KUIELab, KimberleyJensen, FoxJoy, el equipo de UVR con Anjok07 y aufr33, entre otros) y Sabitori solo realiza la conversión y el empaquetado.

El repositorio ocupa 54,4 GB e incluye, entre otros, los paquetes MDX-Net (copias byte a byte de los `.onnx` de UVR, de 28 a 64 MB cada uno) y exportaciones MDX-C basadas en Roformer, SCNet, MDX23C y Bandit. Cada exportación se distribuye como una carpeta `models/<folder>` con un `manifest.json` (parámetros, stems, plan de memoria y datos del modelo original) más sus grafos ONNX, y se descarga mediante el gestor de modelos de Sabitori o su comando `download`, que verifica el sha256 de cada fichero.

Su relevancia es práctica: permite ejecutar la separación de voces, batería, bajo, instrumental, reverberación o público de una mezcla musical en tiempo de inferencia sin depender de PyTorch ni de la aplicación UVR original, y con aceleración por GPU vía DirectML o WebGPU además de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de separación de fuentes (MDX-Net y familia MDX-C: Roformer, SCNet, MDX23C, Bandit); arquitectura exacta por modelo no disponible |
| Parametros totales | No disponible (los paquetes MDX-Net ocupan entre 28 y 64 MB en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; procesa ventanas STFT y chunks gestionados por Sabitori) |
| Tipos de cuantizacion | No disponible (exportaciones ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (procesamiento de audio, no de texto) |
| Licencia | `other` / `per-model`: cada modelo conserva la licencia declarada por su autor o "none stated" si la fuente no indica ninguna |
| Formato de pesos | ONNX (grafos por backend) + `manifest.json` e `index.json` |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias. Por un lado, MDX-Net: modelos de separación de fuentes en dominio espectral (con STFT y chunking) cuyos paquetes son copias literales de los `.onnx` publicados por UVR. Por otro, MDX-C, que incluye modelos basados en Roformer, SCNet, MDX23C y Bandit, exportados a ONNX por los conversores de Sabitori. Los grafos no son separadores autónomos: esperan el preprocesado y postprocesado de Sabitori (STFT, chunking) y se acompañan de un plan de memoria en el manifiesto.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF/DPO no aplican a este tipo de modelo). El autor indica que los pesos fueron entrenados por las personas acreditadas en la model card y que Sabitori solo los convierte. Como control de calidad, cada exportación convertida se verificó frente al modelo torch original en ONNX Runtime CPU, exigiendo una diferencia de SDR superior a 100 dB sobre un chunk o 20 s de ventanas.

## Capacidades

- Separación de fuentes musicales en stems: voces e instrumental, batería, bajo, "other", reverberación y público (crowd), según el modelo.
- Procesamiento audio-a-audio (pipeline `audio-to-audio`) sobre mezclas musicales.
- Ejecución sobre ONNX Runtime con backends DirectML, WebGPU y CPU.
- Gestión de descargas y verificación de integridad (sha256) mediante el gestor de modelos y la CLI de Sabitori.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes: es exclusivamente un conjunto de modelos de separación de audio.
- Capacidades multilingües: no aplica.

## Casos de uso

- Karaoke y pistas de acompañamiento: usar `Kim_Vocal_2` o los modelos `UVR-MDX-NET-Inst_*` para extraer la instrumental y la voz de una canción y generar pistas separadas para karaoke o actuaciones en directo.
- Producción musical y remezclas: separar batería, bajo y "other" con los modelos `kuielab_a_*` para reequilibrar o sustituir instrumentos en una mezcla sin acceso a las pistas originales.
- Limpieza de grabaciones: aplicar `Reverb_HQ_By_FoxJoy` para aislar o atenuar la reverberación en grabaciones de voz o instrumentos antes de mezclar.
- Restauración de audio en directo: usar `UVR-MDX-NET_Crowd_HQ_1` para separar el ruido de público en grabaciones de conciertos o eventos y obtener una mezcla más limpia.
- Integración en aplicaciones de escritorio o web: al estar en ONNX y soportar DirectML y WebGPU, los modelos pueden incrustarse en herramientas nativas o basadas en navegador que necesiten separación de fuentes sin instalar PyTorch.
- Automatización por lotes en servidores: descargar los paquetes con la CLI de Sabitori y procesar catálogos de canciones en CPU o GPU, verificando la integridad de los ficheros antes de la inferencia.
- Investigación en procesamiento de audio: comparar variantes (MDX-Net frente a MDX-C con Roformer, SCNet, MDX23C o Bandit) sobre un mismo conjunto de mezclas para evaluar calidad de separación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la verificación de conversión: SDR superior a 100 dB de diferencia frente al modelo torch original en ONNX Runtime CPU, lo que mide fidelidad de la exportación, no calidad de separación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los paquetes MDX-Net individuales ocupan entre 28 y 64 MB en disco, por lo que la huella en memoria es pequeña y el consumo dominante será el de los buffers de audio (STFT y chunks). El repositorio completo ocupa 54,4 GB, pero solo se descargan los modelos necesarios.
- GPU recomendadas: no se especifican modelos concretos; el autor cita DirectML (GPU en Windows), WebGPU y CPU como backends de ejecución.
- GPU de consumo: por el tamaño de los grafos (decenas de MB), es razonable esperar que quepan en cualquier GPU de consumo moderna, aunque no hay datos publicados de VRAM por modelo.
- Opciones de despliegue: Sabitori (aplicación y CLI) sobre ONNX Runtime con backends DirectML, WebGPU y CPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de paquete | Stems | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabitori_UVR (MDX-Net) | Exportación ONNX de UVR | 28-64 MB por paquete | Vocals/Instrumental, Bass, Drums, Other, Reverb, Crowd | per-model / none stated | Hugging Face (FuouM/Sabitori_UVR) |
| UVR original (model_repo) | Pesos y `.onnx` originales | Similar (los MDX-Net son copias) | Los mismos | none stated en la fuente | GitHub (TRvlvr/model_repo) |
| Sabitori_UVR (MDX-C) | Exportación ONNX de Roformer, SCNet, MDX23C, Bandit | No disponible | No disponible en el extracto | per-model | Hugging Face (FuouM/Sabitori_UVR) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los grafos ONNX no funcionan de forma autónoma: requieren el preprocesado y postprocesado de Sabitori (STFT, chunking) y su `manifest.json`.
- Licencias: la mayoría de los modelos figuran como "none stated" en la fuente original; el repositorio no concede licencia alguna más allá de la del autor. El uso comercial de esos pesos es incierto y debe consultarse con cada autor.
- Los pesos pertenecen a sus autores; el autor del repositorio ofrece retirar cualquier modelo a petición de su autor.
- No hay información sobre sesgos, dominios de entrenamiento ni idiomas (no aplica), ni sobre degradación en géneros musicales concretos.
- Riesgo de artefactos de separación (sangrado entre stems) no cuantificado en la información disponible.
- El repositorio es muy grande (54,4 GB); conviene descargar solo los paquetes necesarios mediante el gestor o la CLI.
- No se documentan requisitos mínimos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FuouM/Sabitori_UVR
- Ultimate Vocal Remover (UVR): https://github.com/Anjok07/ultimatevocalremovergui
- Repositorio de modelos públicos de UVR: https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models
