# FuouM/Sabitori_UVR

## Resumen

Sabitori_UVR es una coleccion de exportaciones ONNX de modelos de separacion de fuentes musicales procedentes del proyecto Ultimate Vocal Remover (UVR). El repositorio lo mantiene el usuario FuouM y no entrena ningun modelo propio: su funcion es convertir los pesos originales de UVR a formato ONNX para que Sabitori, una reimplementacion en Rust de UVR, pueda ejecutarlos sobre ONNX Runtime (DirectML, WebGPU y CPU) replicando la numerica del software original. Los pesos pertenecen a sus autores originales (KimberleyJensen, KUIELab, FoxJoy, aufr33 y el equipo de UVR, entre otros).

El repositorio incluye principalmente la familia MDX-Net, con modelos especializados en la separacion de voces, instrumental, bajo, bateria, "other", reverberacion y publico (crowd). Cada exportacion se empaqueta como una carpeta `models/<folder>` que contiene un `manifest.json` (parametros, stems, plan de memoria y metadatos del modelo UVR) junto con los grafos ONNX correspondientes. Los grafos no son separadores autonomos: esperan el preprocesado y postprocesado propios de Sabitori (STFT y troceado por chunks).

La relevancia de este repositorio es practica: permite ejecutar la coleccion clasica de UVR sin depender de la aplicacion original ni de PyTorch, con verificacion de integridad por sha256 y comprobacion de fidelidad numerica frente al modelo torch original. El repositorio ocupa 24,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de separacion de fuentes de la familia UVR (MDX-Net y MDX-C: Roformer, SCNet, MDX23C, Bandit), exportadas a ONNX |
| Parametros totales | no disponible (depende del modelo; los paquetes MDX-Net ocupan entre 28 y 64 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por chunks con STFT, no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (exportaciones ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | other / per-model: cada peso conserva la licencia de su autor o "none stated" |
| Formato de pesos | ONNX (grafos) mas `manifest.json` por exportacion |

## Arquitectura y entrenamiento

Los modelos son redes de separacion de fuentes musicales entrenadas por sus autores originales dentro del ecosistema UVR. La familia MDX-Net emplea arquitecturas convolucionales sobre representaciones espectrales (STFT) y produce mascaras por stem; la seccion MDX-C agrupa arquitecturas mas recientes como Roformer, SCNet, MDX23C y Bandit. Sabitori no entrena ni ajusta estos modelos: solo realiza la conversion a ONNX y verifica que la salida sea numericamente equivalente al modelo torch original.

La verificacion se realiza sobre ONNX Runtime en CPU, midiendo SDR en dB sobre un chunk o 20 segundos de ventanas; los conversores de Sabitori exigen mas de 100 dB de fidelidad. Los paquetes MDX-Net son copias byte a byte de los ficheros `.onnx` de UVR. No se documentan en la informacion disponible el numero de tokens, la composicion del dataset ni procesos de RLHF o DPO, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Separacion de voces e instrumental en pistas musicales (varios modelos MDX-Net: Kim_Vocal_2, UVR-MDX-NET-Inst_*, UVR_MDXNET_*).
- Separacion de stems especificos: bajo, bateria, "other" y voces (familia kuielab_a_* y kuielab_b_vocals).
- Eliminacion o aislamiento de reverberacion (Reverb_HQ_By_FoxJoy).
- Separacion de publico y ruido de crowd (UVR-MDX-NET_Crowd_HQ_1).
- Generacion de pistas karaoke mediante modelos especificos (UVR_MDXNET_KARA y KARA_2).
- Ejecucion sobre ONNX Runtime con backends DirectML (Windows), WebGPU y CPU.
- Integracion con Sabitori mediante descarga automatica desde `index.json` y verificacion sha256 de cada fichero.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: es un modelo de audio-to-audio.

## Casos de uso

- Produccion de karaoke: usar UVR_MDXNET_KARA o KARA_2 para aislar la instrumental y eliminar las voces de una mezcla, obteniendo una pista lista para cantar sin necesidad de instalar UVR.
- Remezcla y edicion musical: separar voces, bajo, bateria y "other" con la familia kuielab para reequilibrar niveles o sustituir un instrumento en un proyecto de produccion.
- Restauracion de grabaciones: aplicar Reverb_HQ_By_FoxJoy para reducir la reverberacion de grabaciones en salas con acustica deficiente antes de un proceso de masterizacion.
- Limpieza de audio en directo: usar UVR-MDX-NET_Crowd_HQ_1 para atenuar el ruido de publico en grabaciones de conciertos o eventos y mejorar la intelligibilidad de la voz principal.
- Extraccion de muestras para bibliotecas de sonido: aislar stems vocales o instrumentales de un catalogo para construir sample packs con licencia verificada por modelo.
- Pipelines de postproduccion automatizados: integrar los grafos ONNX en un servicio propio sobre ONNX Runtime (CPU o WebGPU) para procesar lotes de pistas sin depender de la GUI de UVR.
- Investigacion en separacion de fuentes: comparar el comportamiento de distintas arquitecturas (MDX-Net, Roformer, SCNet, MDX23C, Bandit) sobre un mismo corpus usando una unica interfaz de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta la verificacion de fidelidad de la conversion: SDR en dB sobre un chunk o 20 segundos de ventanas, con un umbral de mas de 100 dB para aceptar cada exportacion. No se aportan cifras de SDR, SI-SDR ni metricas perceptuales por modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los paquetes MDX-Net ocupan entre 28 y 64 MB, por lo que la huella en memoria es reducida en comparacion con modelos generativos.
- GPU recomendadas: no se especifican; Sabitori soporta DirectML (GPU en Windows), WebGPU y CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido de los grafos, aunque no se documentan requisitos minimos concretos.
- Opciones de despliegue: Sabitori (aplicacion y CLI con comando `download`), ONNX Runtime con backends DirectML, WebGPU o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Stems | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sabitori_UVR (MDX-Net) | Separacion de fuentes UVR | Voces, instrumental, bajo, bateria, other, reverb, crowd | ONNX | per-model / none stated | Hugging Face (FuouM/Sabitori_UVR) |
| UVR original (repositorio de modelos) | Separacion de fuentes UVR | Mismos stems | `.onnx` y `.pth` | none stated en la mayoria | GitHub (TRvlvr/model_repo) |
| Demucs (Meta) | Separacion de fuentes | Voces, bateria, bajo, other | PyTorch | MIT (codigo y pesos, segun version) | GitHub y Hugging Face |

La comparativa con Demucs se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos ONNX no son separadores autonomos: requieren el preprocesado y postprocesado de Sabitori (STFT y troceado por chunks) para funcionar correctamente.
- La licencia es "other / per-model": cada peso conserva la licencia de su autor o figura como "none stated". No se concede ninguna licencia adicional mas alla de la del autor, lo que limita el uso comercial en aquellos modelos sin licencia declarada.
- Varios modelos (familia kuielab, KimberleyJensen, FoxJoy, equipo UVR) no declaran licencia sobre los pesos, aunque el codigo de KUIELab sea MIT; conviene verificar antes de un uso en produccion.
- El autor se reserva el derecho de retirar modelos a peticion de sus autores originales mediante issue o discussion en el repositorio.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; los riesgos se refieren a artefactos de separacion (sangrado entre stems, perdida de detalle) no cuantificados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion por terceros.
- No se especifican requisitos minimos de hardware ni latencias, lo que dificulta planificar despliegues con garantias de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FuouM/Sabitori_UVR
- Ultimate Vocal Remover (UVR): https://github.com/Anjok07/ultimatevocalremovergui
- Repositorio de modelos publicos de UVR: https://github.com/TRvlvr/model_repo/releases/tag/all_public_uvr_models
