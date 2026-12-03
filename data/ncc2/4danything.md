# ncc2/4DAnything

## Resumen

4DAnything es un modelo de reconstruccion 4D feed-forward en el salvaje (in-the-wild) desarrollado por el autor ncc2. Resuelve el problema de reconstruir geometria y apariencia dinamicas a partir de video, generando Gaussianos canonicos y una deformacion por fotograma que permite representar escenas en movimiento sin optimizacion por escena. Se distribuye como pesos de inferencia complementarios a un repositorio de codigo, no como un modelo de lenguaje.

Tecnicamente se compone de tres checkpoints: un backbone de video para la etapa de estructura dispersa (forma y disposicion en espacio de camara), un backbone de video para la etapa de latente estructurado (apariencia) y un decodificador 4D que produce los Gaussianos canonicos y la deformacion por fotograma. Los pesos derivan de un ajuste fino sobre SAM 3D Objects, que tambien es necesario en inferencia y requiere solicitud de acceso aparte por estar restringido.

Es relevante ahora porque aborda la reconstruccion 4D generalizable sin optimizacion por escena, un paso hacia pipelines de captura y generacion de contenido dinamico mas practicos. El repositorio ocupa 7,1 GB y se publica bajo la licencia SAM, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de video + decodificador 4D con Gaussian splatting (etapas de estructura dispersa y latente estructurado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | SAM License (license_name: sam-license) |
| Formato de pesos | PyTorch (.pt): `ss.pt`, `slat.pt`, `decoder.pt` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline feed-forward en tres piezas. `ss.pt` contiene el backbone de video de la etapa de estructura dispersa, que estima forma y disposicion en espacio de camara. `slat.pt` contiene el backbone de video de la etapa de latente estructurado, encargada de la apariencia. `decoder.pt` es el decodificador 4D que emite Gaussianos canonicos (G*) junto con una deformacion por fotograma, lo que permite animar la representacion canonica a lo largo del tiempo. El paradigma es de reconstruccion 4D basada en Gaussian splatting, con representacion canonica mas campo de deformacion temporal.

Los pesos son un ajuste fino de SAM 3D Objects, que es requisito en inferencia y esta sujeto a acceso restringido (gated) en Hugging Face. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La descarga de checkpoints se realiza mediante el script del repositorio de codigo (`scripts/download_checkpoints.sh`) tras autenticarse con `hf auth login`.

## Capacidades

- Reconstruccion 4D a partir de video: genera geometria y apariencia dinamicas con Gaussianos canonicos y deformacion por fotograma.
- Reconstruccion 3D de objetos (pipeline image-to-3D), heredada del ajuste sobre SAM 3D Objects.
- Generacion de representaciones Gaussianas canonicas (G*) con animacion temporal asociada.
- Estimacion de forma y disposicion en espacio de camara mediante la etapa de estructura dispersa.
- Modelado de apariencia mediante latente estructurado.
- Inferencia feed-forward sin optimizacion por escena, segun la descripcion del proyecto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, thinking mode, vision general, audio ni otras capacidades de modelos de lenguaje.

## Casos de uso

- Reconstruccion de objetos en movimiento a partir de video: se alimenta el video al backbone y el decodificador produce Gaussianos canonicos con deformacion por fotograma, adecuado para capturar geometria dinamica sin optimizacion por escena.
- Digitalizacion de assets 3D animados: a partir de una captura de video se obtiene una representacion canonica mas deformacion, util para reutilizar el asset en motores de render o pipelines de VFX.
- Prototipado de captura volumetrica: el enfoque feed-forward permite procesar clips sin un paso de ajuste por escena, lo que simplifica la experimentacion con nuevas capturas.
- Investigacion en reconstruccion 4D: los tres checkpoints separados (estructura, apariencia y decodificador) permiten analizar y sustituir etapas del pipeline en estudios academicos.
- Generacion de contenido dinamico para entornos simulados: la representacion canonica con deformacion temporal encaja en la creacion de activos animados para simuladores o videojuegos.
- Integracion en pipelines image-to-3D existentes: al derivar de SAM 3D Objects y requerirlo en inferencia, puede incorporarse donde ya se use ese modelo para anadir la dimension temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante PyTorch con los pesos `ss.pt`, `slat.pt` y `decoder.pt`; requiere ademas SAM 3D Objects (gated) en tiempo de inferencia. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamano del repositorio de pesos: 7,1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 4DAnything | no disponible | no disponible | Reconstruccion 4D feed-forward | SAM License | Pesos en Hugging Face, requiere SAM 3D Objects |
| SAM 3D Objects | no disponible | no disponible | Reconstruccion 3D de objetos | SAM License | Gated en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia SAM: el uso comercial esta condicionado por los terminos de la SAM License; es necesario revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Dependencia de SAM 3D Objects: es obligatorio en inferencia y su acceso esta restringido (gated), lo que anade un paso de solicitud y posibles restricciones adicionales.
- No es un modelo de lenguaje: no ofrece generacion de texto, razonamiento, codigo ni tool calling; no debe evaluarse como un LLM.
- Sin datos de benchmarks: no hay evidencia publicada de calidad de reconstruccion en la informacion disponible.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma: no aplica en el sentido habitual de modelos de lenguaje, pero tampoco se documentan sesgos en los datos de entrenamiento.
- Requisitos de hardware no documentados: el despliegue exige planificacion propia de VRAM y GPU.
- Idiomas soportados: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ncc2/4DAnything
- Pagina del proyecto: https://4danything.github.io/
- Codigo: https://github.com/4DAnything/4DAnything
- SAM 3D Objects (requerido en inferencia): https://huggingface.co/facebook/sam-3d-objects
