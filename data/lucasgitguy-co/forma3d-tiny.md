# Lucasgitguy-co/forma3d-tiny

## Resumen

Forma3D-Tiny v0.2 es un modelo experimental de imagen a 3D desarrollado por Lucasgitguy-co, orientado a la reconstruccion de nubes de gaussianas 3D (Gaussian splatting) a partir de imagenes ortograficas de objetos centrados. Se trata de un ajuste fino (post-entrenamiento) del checkpoint sintetico de Image3D Student, con una rejilla de representacion de 16 al cubo y 306.321 parametros segun la model card (429.201 parametros de pesos completos en los metadatos del Hub).

El modelo es un prototipo de investigacion, no un sistema de proposito general de foto a 3D. Su interes radica en ser una linea base compacta y reproducible para estudiar supervision mediante mallas proxy y gaussianas isotropicas, entrenada exclusivamente con subconjuntos de Objaverse (CC0) y 3D-Collection de Scenario Labs (CC-BY-4.0). La salida es un fichero PLY de gaussianas, no una malla triangular.

Con 54 descargas y publicado bajo licencia Apache-2.0, es relevante como referencia metodologica y como ejemplo de pipeline ligero que puede ejecutarse en Mac (MPS) o CPU, aunque sus metricas actuales no garantizan calidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de imagen a nubes de gaussianas 3D; rejilla 16^3, salida PLY de gaussianas isotropicas) |
| Parametros totales | 306.321 segun model card; 429.201 en metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision 3D, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (model.pt) |

## Arquitectura y entrenamiento

Forma3D-Tiny v0.2 parte de Image3D Student y se post-entrena sobre un checkpoint de demostracion sintetica. La representacion de salida son nubes de gaussianas isotropicas sobre una rejilla de 16 al cubo, generadas a partir de imagenes ortograficas renderizadas desde las propias nubes proxy. El modelo no realiza destilacion de profesores como Idol, Hunyuan, InstantMesh o Hi3D, y no se ha entrenado con fotografias naturales ni con conjuntos como MultiScan, 3D-Front, Show3D o Voxel51.

Los datos de entrenamiento son exclusivamente Objaverse (CC0) y 3D-Collection de Scenario Labs (CC-BY-4.0), con procedencia por activo en ATTRIBUTIONS.json. Los objetos originales se centran y escalan uniformemente en un cubo de ancho 0,9, se muestrean en superficie y se convierten en objetivos de gaussianas isotropicas. Un 15% de particion de test independiente queda excluido del entrenamiento y de la seleccion de checkpoint. El checkpoint seleccionado es el paso 4800 de una ejecucion de 5000 pasos.

## Capacidades

- Generacion de nubes de gaussianas 3D (PLY) a partir de imagenes ortograficas de objetos centrados sobre fondo negro.
- Reconstruccion de geometria aproximada mediante supervision de mallas proxy.
- Salida en formato Gaussian PLY, no en malla triangular.
- Ejecucion en CPU (`--device cpu`) y en Apple Silicon via MPS (`--device mps`); soporte CUDA implementado pero no probado por el autor.
- Carga de pesos sin pickle mediante `safetensors`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni modo thinking.
- No es un modelo de foto a 3D de proposito general: las fotografias naturales quedan fuera de la distribucion verificada.

## Casos de uso

- Investigacion academica sobre supervision de mallas proxy: el modelo sirve como linea base reproducible para comparar tecnicas de reconstruccion 3D a partir de una unica vista, con particion de test documentada y comandos de reproduccion en COMMANDS.md.
- Prototipado rapido en Mac o CPU: gracias al script `setup-mac.sh` y a la ejecucion en MPS/CPU, permite validar pipelines de imagen a gaussianas sin acceso a GPU dedicada.
- Generacion de activos sinteticos de baja fidelidad: util para poblar escenas de prueba con objetos centrados sobre fondo negro en flujos de renderizado o simulacion preliminar.
- Evaluacion de metodos de calibracion: el repositorio incluye `calibration/README.md` y la herramienta lvw-calibrate, por lo que el modelo puede usarse como banco de pruebas para estudiar calibracion de modelos 3D compactos.
- Educacion y demostracion de Gaussian splatting: la salida PLY puede visualizarse con `image3d preview` para ilustrar el concepto de nubes de gaussianas a estudiantes.
- Base para ajuste fino: el directorio `training/` documenta como reentrenar y afinar el modelo, lo que permite extenderlo a dominios propios con objetos centrados sobre fondo negro.
- Integracion en pipelines de investigacion sobre deduplicacion y agrupacion de vistas: el modelo expone la problematica de duplicados cercanos pese al agrupamiento por fuente y la deduplicacion exacta por bytes.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre 14 objetos de test independientes y 60 vistas de test:

| Metrica | Base | Post-entrenado |
|---|---|---|
| Test loss | 0,842823 | 0,584055 |
| Occupancy IoU | 0,272567 | 0,307005 |

Los resultados completos y las comprobaciones estan en `evaluation.json`. Estas cifras miden reconstruccion aproximada de proxy sobre la distribucion de datos renderizados; no demuestran fotorrealismo, mallas cerradas, calidad de produccion ni fidelidad de texturas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; con 306.321 parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el autor solo ha verificado ejecucion en Mac con MPS y en CPU. El soporte CUDA esta implementado pero no probado.
- GPU consumer: por tamano de parametros es previsible que quepa en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), aunque no hay mediciones publicadas.
- Opciones de despliegue: comandos `image3d generate` y `image3d preview` del paquete image3d_student; carga directa con `safetensors` y PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forma3D-Tiny v0.2 | 306.321 (model card) / 429.201 (Hub) | No aplica | Test loss 0,584; IoU 0,307 | Apache-2.0 | Hugging Face (54 descargas) |
| Image3D Student (modelo base) | No disponible | No aplica | No disponible | No disponible | Hugging Face (Lucasgitguy-co/image3d-student) |
| Forma3D-Tiny 2 (nueva version) | No disponible | No aplica | No disponible | No disponible | Hugging Face (Lucasgitguy-co/forma3d-tiny-2) |
| Idol, Hunyuan, InstantMesh, Hi3D | No disponible | No aplica | No disponible | No disponible | Mencionados solo como referencia de que no se uso destilacion desde ellos |

No se han publicado comparativas directas con otros modelos de imagen a 3D en la informacion disponible.

## Limitaciones y advertencias

- Prototipo de investigacion: el propio autor lo describe como linea base aproximada, no como modelo de proposito general de foto a 3D.
- Distribucion de entrada restringida: solo funciona con objetos centrados sobre fondo negro; las fotografias naturales quedan fuera de la distribucion verificada.
- Salida no mallada: genera gaussianas PLY, no mallas triangulares cerradas ni texturas fieles.
- Metricas bajas: IoU de ocupacion de 0,307 indica reconstruccion geometrica muy aproximada.
- Posibles duplicados cercanos en los datos pese al agrupamiento por fuente y la deduplicacion exacta por bytes.
- La licencia Apache-2.0 cubre codigo y pesos, pero las licencias de los conjuntos de datos y activos individuales son independientes (CC0 para Objaverse, CC-BY-4.0 para Scenario); es obligatorio conservar ATTRIBUTIONS.json y consultar DATASETS.md.
- La licencia no concede derechos sobre marcas registradas ni semejanzas de terceros.
- Soporte CUDA implementado pero no probado por el autor; solo MPS y CPU estan verificados.
- Existe una version mas reciente (Lucasgitguy-co/forma3d-tiny-2) que el autor marca como `new_version`.
- No hay informacion sobre sesgos, alucinacion ni rendimiento multilingue porque el modelo no es linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/forma3d-tiny
- Modelo base: https://huggingface.co/Lucasgitguy-co/image3d-student
- Nueva version: https://huggingface.co/Lucasgitguy-co/forma3d-tiny-2
- Coleccion de modelos 3D: https://huggingface.co/collections/Lucasgitguy-co/3d-models-6aec32e4523500e7a7a8cabd
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Informe tecnico y documentacion: docs/paper.md, docs/paper.pdf, docs/citation.bib, docs/MODEL_INDEX.md (dentro del repositorio)
- Datasets referenciados: allenai/objaverse, scenario-labs/3d-collection
