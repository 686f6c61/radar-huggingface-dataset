# micklee17/protein-ligand-affinity-web-assets

## Resumen

`micklee17/protein-ligand-affinity-web-assets` no es un modelo de lenguaje ni un modelo entrenado publicable en el sentido habitual: es un repositorio de activos binarios (pesos y rejillas de entrada) que dan soporte a la web del proyecto HKMU AI4S Lab sobre predicción de afinidad proteína-ligando (proyecto UGC/FDS16/E16/23). El repositorio pesa 4,5 GB y contiene tres ficheros principales: un inicializador FP32 exportado del checkpoint completo de cribado DL-FSG/Fusion para MAO-B, y dos rejillas de entrada preparadas para el software externo GNINA (`crossdock_default2018`) a partir de los complejos cristalográficos 1HSG y 1HVR.

Su relevancia es acotada y de tipo reproducible: la web fija un commit completo del repositorio, verifica el tamaño en bytes y el SHA-256 de cada fichero antes de la inferencia y cachea las descargas en el navegador del visitante. Los ficheros solo se descargan cuando el usuario inicia explícitamente el análisis correspondiente. No hay información sobre arquitectura de red neuronal, número de parámetros, contexto, idiomas ni licencia general del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se menciona un checkpoint DL-FSG/Fusion para MAO-B, sin detalles de capas) |
| Parametros totales | no disponible (el fichero de pesos FP32 ocupa 891.289.600 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el peso publicado es FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | no disponible como licencia global; se retiene el aviso BSD-3-Clause de MCANet en `FUSION-UPSTREAM-LICENSE.txt`, que no cubre materiales de investigación no relacionados |
| Formato de pesos | `.bin` (inicializador FP32 y rejillas binarias de GNINA); también se distribuyen ficheros ONNX y arrays de pesos con la web |

Ficheros incluidos y verificación:

| Fichero | Bytes | SHA-256 |
|---|---:|---|
| `54ee06307f6dc6b27bf8894ebe5944d010aef4c9e05e8336e6a01b7ca01975d1.bin` | 891.289.600 | `54ee06307f6dc6b27bf8894ebe5944d010aef4c9e05e8336e6a01b7ca01975d1` |
| `1hsg-grid.bin` | 12.386.304 | `d751536593597e4002254a76f3b149954242e9daf4eda173a6237992cfa41fe9` |
| `1hvr-grid.bin` | 12.386.304 | `32bfe625f20b4f926679878ee75bad1a30133c10f5861e80afb9907f256e3022` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del checkpoint. Indica que el fichero de pesos content-addressed es un inicializador FP32 sin modificar, exportado del checkpoint completo de cribado DL-FSG/Fusion para MAO-B, y que se usa junto con ficheros ONNX más pequeños y arrays de pesos distribuidos con la web. La referencia técnica asociada es el artículo "Deep learning on the fusion of chemical sequences and molecular grids" (DOI 10.1051/bioconf/202623202002), que no se detalla en la información disponible.

Las dos rejillas (`1hsg-grid.bin` y `1hvr-grid.bin`) son tensores de entrada preparados para el modelo externo GNINA `crossdock_default2018`, generados a partir de los complejos cristalográficos 1HSG y 1HVR con libmolgrid 0.5.5. GNINA y gnina-torch son software externo acreditado en la web y en sus avisos. No se aportan datos sobre volumen de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de afinidad proteína-ligando en el contexto del proyecto HKMU AI4S Lab (cribado DL-FSG/Fusion sobre MAO-B).
- Suministro de tensores de rejilla precalculados para el modelo GNINA `crossdock_default2018` sobre los complejos 1HSG y 1HVR.
- Verificación de integridad por SHA-256 y tamaño en bytes antes de la inferencia en la web.
- Descarga bajo demanda: los ficheros solo se solicitan cuando el visitante inicia el análisis.
- Caché en el navegador del visitante de las descargas completadas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reproducibilidad de cribado virtual: la web fija un commit del repositorio y verifica byte count y SHA-256 de cada activo antes de ejecutar la inferencia, lo que permite reproducir exactamente los resultados publicados del proyecto.
- Análisis interactivo en navegador: un visitante puede lanzar el análisis de afinidad para los complejos 1HSG y 1HVR descargando solo los ficheros necesarios, con caché local para evitar descargas repetidas.
- Evaluación de docking con GNINA: las rejillas `1hsg-grid.bin` y `1hvr-grid.bin` sirven como tensores de entrada para `crossdock_default2018` en flujos con GNINA o gnina-torch.
- Auditoría de artefactos científicos: los hashes SHA-256 publicados permiten comprobar la integridad de los activos en pipelines de CI o en revisiones por pares.
- Reutilización del inicializador FP32: el fichero de 891 MB puede emplearse como punto de partida para experimentos sobre el checkpoint DL-FSG/Fusion de MAO-B, siempre que se respeten los avisos de licencia.
- Docencia y demostración: el proyecto sirve como ejemplo de publicación reproducible de activos de inferencia con verificación criptográfica y carga diferida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia de almacenamiento, el inicializador FP32 ocupa 891.289.600 bytes (aproximadamente 850 MiB) y cada rejilla 12.386.304 bytes (aproximadamente 11,8 MiB); el repositorio completo ocupa 4,5 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la web distribuida por el proyecto usa ficheros ONNX y arrays de pesos; GNINA y gnina-torch son el software externo asociado a las rejillas. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de activos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos comparables de la misma categoría (activos de inferencia para predicción de afinidad proteína-ligando).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval o GSM8K ni desplegarse con servidores de inferencia de LLM.
- Las rejillas son tensores de entrada, no mediciones experimentales ni modelos entrenados nuevos.
- La licencia global del repositorio no está declarada; el aviso BSD-3-Clause de MCANet en `FUSION-UPSTREAM-LICENSE.txt` no constituye una licencia general para materiales de investigación no relacionados. Antes de uso comercial debe aclararse con el titular.
- La publicación de los activos fue autorizada por el propietario de la investigación el 25 de septiembre de 2026, según la model card; conviene verificar el alcance de dicha autorización.
- El uso de GNINA y gnina-torch está sujeto a sus propias licencias y condiciones, ajenas a este repositorio.
- El repositorio no incluye la web ni los manifiestos de inferencia validados, que se mantienen en el repositorio GitHub del proyecto; sin ellos los activos no son directamente ejecutables.
- No hay información sobre sesgos, tasas de alucinación ni cobertura idiomática porque no aplica a este tipo de artefacto.
- El tamaño total (4,5 GB) y el fichero de pesos de 891 MB pueden ser problemáticos en entornos con ancho de banda o almacenamiento limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/micklee17/protein-ligand-affinity-web-assets
- Web del proyecto: https://hkmu-ai4s-lab.github.io/protein-ligand-affinity/
- Código y manifiestos: https://github.com/HKMU-AI4S-Lab/protein-ligand-affinity
- Artículo DL-FSG/Fusion: https://doi.org/10.1051/bioconf/202623202002
- Artículo GNINA 1.0: https://doi.org/10.1186/s13321-021-00522-2
- gnina-torch: https://github.com/RMeli/gnina-torch/tree/5196d00ec78738428313a1af9a11bf73c550edd3
