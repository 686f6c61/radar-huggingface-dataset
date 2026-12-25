# JerryJerryLiu/Duetcrafter

## Resumen

DuetCrafter es un conjunto de pesos de difusion para generacion de geometria 3D publicado por el usuario JerryJerryLiu en Hugging Face. El modelo se obtiene afinando Step1X-3D para convertirlo en un modelo multivista y destilando unicamente el modulo de geometria. La generacion de texturas no se destila y reutiliza los modelos oficiales preentrenados de TRELLIS.2, cuyos pesos no se alojan en este repositorio.

El repositorio ocupa 18,6 GB y se distribuye en formato safetensors para la libreria diffusers, con pesos organizados bajo el directorio `step1x/` y ficheros de procedencia y licencias. El modelo declara el idioma ingles en la model card, aunque al tratarse de un generador 3D la relevancia del idioma es limitada. Su interes actual radica en que combina pesos afinados de Step1X-3D con un paquete de licencias por componentes que afecta directamente al uso comercial.

No se trata de un modelo de lenguaje: no genera texto ni codigo, sino geometria 3D a partir de entradas visuales, con arquitectura de difusion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para generacion de geometria 3D (fine-tune multivista de Step1X-3D, destilada) |
| Parametros totales | No disponible (el repo pesa 18,6 GB; se desconoce el desglose por componente) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card); no aplica a la salida 3D |
| Licencia | `duetcrafter-component-licenses` (licencia por componentes, con terminos Apache-2.0, CC BY-NC 4.0, MIT y otros) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

DuetCrafter parte de Step1X-3D, un modelo de difusion para generacion 3D, y lo afina para funcionar como modelo multivista. Sobre ese fine-tune se aplica destilacion exclusivamente al modelo de geometria. El modulo de texturizado no se destila: se reutilizan los modelos preentrenados oficiales de TRELLIS.2 (repositorio microsoft/TRELLIS.2-4B de 4B parametros) para la generacion de textura, por lo que los pesos de textura no estan incluidos en este repositorio.

El paquete incorpora pesos auxiliares de segmentacion de fondo (BRIA RMBG-2.0) junto con arquitecturas BiRefNet, Swin Transformer y PVT, y utiliza DINOv2 (incluido) y DINOv3 (encoder externo de textura). El repositorio incluye `checkpoints.json` con tamanos y sumas SHA-256, y un fichero de procedencia (`PROVENANCE.json`) que documenta el origen de cada componente. No se detalla en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO, que en cualquier caso no aplican a un generador 3D.

## Capacidades

- Generacion de geometria 3D a partir de entrada visual (enfoque multivista) mediante difusion.
- Produccion de representaciones 3D compatibles con el ecosistema TRELLIS.2 para la etapa de texturizado.
- Segmentacion de fondo automatizada mediante los pesos BRIA RMBG-2.0 incluidos.
- Extraccion de caracteristicas visuales con DINOv2 y, para la etapa de textura, DINOv3.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni tool calling.
- No es un modelo de agentes ni soporta razonamiento multi-paso conversacional.
- Capacidades multilingues no aplicables (salida 3D).

## Casos de uso

- Prototipado rapido de assets 3D: generar mallas de objetos a partir de imagenes de referencia para pruebas de concepto en pipelines de videojuegos o animacion, aprovechando el fine-tune multivista.
- Generacion de catalogos de producto en 3D: crear modelos 3D de articulos a partir de fotografias, con segmentacion de fondo incluida (BRIA RMBG-2.0) para limpiar las entradas.
- Investigacion en difusion 3D: usar los pesos destilados de geometria como base reproducible para experimentos academicos no comerciales, dado el empaquetado con checksums y procedencia.
- Herramientas de diseno asistido: integrar la generacion de geometria en flujos de modelado para obtener borradores 3D que un artista refina despues.
- Tuberias de texturizado con TRELLIS.2: combinar la geometria de DuetCrafter con los modelos oficiales de textura de microsoft/TRELLIS.2-4B para obtener activos 3D completos.
- Evaluacion tecnica de la destilacion: comparar la calidad de geometria del modelo destilado frente a Step1X-3D original en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo pesa 18,6 GB, por lo que la inferencia en precisiones habituales de difusion 3D requerira GPUs con memoria suficiente para cargar los pesos de geometria y los auxiliares (DINOv2, RMBG-2.0).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, se anticipa necesidad de GPUs de gama alta o profesional (A100/H100 o similares), pero no hay datos confirmados.
- Encaje en GPU de consumo: no confirmado; 18,6 GB de pesos completos superan la VRAM de la mayoria de GPUs de consumo en precision completa, y no se documentan versiones cuantizadas.
- Opciones de despliegue: el repositorio declara la libreria diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion 3D). El codigo asociado esta en el repositorio GitHub LiuLiuJerry/CraftCharactor (rama opensource).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DuetCrafter | Difusion 3D (geometria) | No disponible | No aplica | Licencia por componentes | Hugging Face (JerryJerryLiu/Duetcrafter) |
| Step1X-3D | Difusion 3D | No disponible | No aplica | No disponible | Modelo base del fine-tune |
| TRELLIS.2-4B | Generacion 3D con textura | 4B (repo oficial) | No aplica | No disponible | microsoft/TRELLIS.2-4B |

Los datos de parametros, rendimiento y licencia de Step1X-3D y TRELLIS.2-4B no estan completos en la informacion disponible, por lo que la comparativa es orientativa.

## Limitaciones y advertencias

- Restriccion comercial critica: los pesos de fondo BRIA RMBG-2.0 se distribuyen bajo CC BY-NC 4.0 y prohiben el uso comercial sin un acuerdo separado con BRIA.
- Licencia por componentes: la licencia del repositorio no es una licencia unica; mezcla Apache-2.0 (Step1X-3D, DINOv2), MIT (BiRefNet, Swin Transformer), Apache-2.0 (PVT) y terminos especificos de DINOv3 y de Hunyuan3D 2.1 / FlashVDM presentes en el paquete de licencias.
- El encoder de textura DINOv3 no esta incluido y se rige por su propia licencia, distinta de la del resto del paquete.
- La generacion de texturas depende de descargar los modelos de microsoft/TRELLIS.2-4B por separado; no esta incluida.
- Riesgo de alucinacion geometrica: como modelo de difusion, puede producir geometrias incoherentes o artefactos, especialmente con entradas fuera de dominio.
- No se documentan datasets de entrenamiento, sesgos ni evaluaciones cuantitativas, lo que dificulta validar su calidad en produccion.
- El modelo es reciente (creado el 22 de diciembre de 2026) y no presenta descargas ni likes, por lo que no existe evidencia publica de su robustez.
- Uso en produccion: conviene revisar `NOTICE`, `THIRD_PARTY_LICENSES.md` y `PROVENANCE.json` antes de cualquier despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/JerryJerryLiu/Duetcrafter
- Licencia: https://huggingface.co/JerryJerryLiu/Duetcrafter/blob/main/LICENSE
- Repositorio de codigo: https://github.com/LiuLiuJerry/CraftCharactor/tree/opensource#checkpoints
- Pesos de textura TRELLIS.2-4B: https://huggingface.co/microsoft/TRELLIS.2-4B
- BRIA RMBG-2.0: https://huggingface.co/briaai/RMBG-2.0
- BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Swin Transformer: https://github.com/microsoft/Swin-Transformer
- PVT: https://github.com/whai362/PVT
- DINOv3: https://github.com/facebookresearch/dinov3
