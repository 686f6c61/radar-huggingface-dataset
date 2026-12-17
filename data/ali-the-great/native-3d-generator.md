# Ali-the-great/native-3d-generator

## Resumen

Native 3D Generator es un repositorio publicado por el usuario Ali-the-great en Hugging Face que implementa un pipeline de generación de mallas 3D a partir de una imagen. El flujo combina un transformer de flow matching que predice un latente VecSet a partir de la imagen de entrada, un decodificador VAE que convierte ese latente en un campo de distancia con signo (SDF) y una extracción final de malla mediante marching cubes exportada a GLB. El repositorio incluye tanto una implementación de referencia desde cero (`core/vecset_vae.py` y `core/flow_dit.py`) como una aplicación Gradio (`app.py`) que, en la práctica, ejecuta los pesos preentrenados de Hunyuan3D-2 mini de Tencent.

El interés del proyecto es doble: por un lado sirve como material didáctico para entender cómo se entrena un VAE de formas VecSet y un DiT de rectified flow con adaLN-zero, cross-attention de imagen y muestreo con CFG; por otro, ofrece una aplicación lista para desplegar como Space de Gradio. No se trata de un modelo con pesos propios publicados: el repositorio no distribuye checkpoints entrenados del pipeline descrito, sino código y una app que depende de pesos de terceros. El número de descargas y likes es cero y la fecha de creación indicada es diciembre de 2026, lo que sugiere un proyecto recién publicado y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT de rectified flow con adaLN-zero y cross-attention de imagen; VAE VecSet para formas (puntos de superficie a tokens latentes a SDF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (el autor remite a la licencia de Hunyuan3D para los pesos preentrenados) |
| Formato de pesos | no disponible (el repositorio contiene código PyTorch y la app carga pesos de Hunyuan3D-2 mini) |

## Arquitectura y entrenamiento

El pipeline descrito en la model card tiene cuatro etapas: imagen a latente 3D mediante un transformer de flow matching, latente a SDF mediante un decodificador VAE, extracción de malla con marching cubes y exportación a GLB. El componente `core/vecset_vae.py` es un VAE de formas VecSet escrito desde cero que transforma puntos de superficie en tokens latentes y de ahí en un SDF. El componente `core/flow_dit.py` es un DiT de rectified flow también escrito desde cero, con adaLN-zero, cross-attention sobre la imagen condicionante y muestreo con classifier-free guidance.

No se especifican en la información disponible el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El único entrenamiento mencionado es el de `selftest.py`, que entrena el VAE sobre un toro analítico y extrae una malla en CPU, lo que confirma que se trata de una implementación de referencia para aprendizaje y para entrenar modelos propios. La aplicación `app.py` no usa esos componentes entrenados desde cero, sino los pesos preentrenados de Hunyuan3D-2 mini de Tencent.

## Capacidades

- Generación de mallas 3D (formato GLB) a partir de una única imagen de entrada.
- Pipeline image-to-3D completo: codificación de imagen, predicción de latente VecSet, decodificación a SDF y extracción de superficie por marching cubes.
- Implementación de referencia de un VAE de formas VecSet entrenable desde cero.
- Implementación de referencia de un DiT de rectified flow con adaLN-zero, cross-attention de imagen y muestreo con CFG.
- Aplicación Gradio lista para desplegar como Space de Hugging Face.
- Script de autotest (`selftest.py`) que entrena el VAE sobre un toro analítico y extrae una malla en CPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe.

## Casos de uso

- Prototipado rápido de assets 3D: un desarrollador puede subir una imagen de un objeto y obtener una malla GLB para previsualizar en un motor o visor, usando la app Gradio con Hunyuan3D-2 mini sobre GPU CUDA.
- Aprendizaje de modelos generativos 3D: el código de `core/vecset_vae.py` y `core/flow_dit.py` permite estudiar y modificar un VAE VecSet y un DiT de rectified flow sin depender de frameworks externos.
- Entrenamiento de modelos propios: el repositorio está pensado explícitamente para entrenar un modelo propio, partiendo del VAE y del DiT de referencia y sustituyendo los pesos de Tencent por checkpoints propios.
- Docencia y experimentación con flow matching: `selftest.py` entrena el VAE sobre un toro analítico en CPU, lo que sirve para validar el pipeline completo sin GPU ni datasets reales.
- Despliegue como demo pública: el repositorio está estructurado como Space de Gradio, con el bloque de metadatos YAML indicado en la model card para publicarlo en Hugging Face.
- Generación de mallas para impresión 3D o visualización: la salida SDF convertida con marching cubes y exportada a GLB es directamente consumible por visores y herramientas de impresión.
- Integración en pipelines de diseño: al ser código PyTorch abierto, los componentes pueden importarse y encadenarse en scripts propios de generación de assets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La app Gradio (`app.py`) ejecuta Hunyuan3D-2 mini sobre una GPU CUDA; en hardware CPU solo muestra un aviso, según la model card.
- Para desplegar como Space, la model card indica que Hugging Face requiere PRO para alojar un Space Gradio en CPU gratuito y una GPU (L4, A10G o ZeroGPU) para generar.
- `selftest.py` puede ejecutarse en CPU, ya que entrena el VAE sobre un toro analítico y extrae la malla sin GPU.
- No se especifican requisitos de VRAM, GPU recomendadas, latencia ni throughput para el pipeline completo.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el despliegue previsto es Gradio Space.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Native 3D Generator (Ali-the-great) | no disponible | no disponible | no disponible | other | Repositorio en Hugging Face, sin descargas ni likes |
| Hunyuan3D-2 mini (Tencent) | no disponible | no disponible | no disponible | Licencia Hunyuan3D (con límites regionales) | Pesos preentrenados usados por la app |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no publica pesos propios entrenados: la app depende de los pesos preentrenados de Hunyuan3D-2 mini de Tencent, por lo que su uso queda sujeto a la licencia de Hunyuan3D, incluidos los límites regionales que el autor menciona.
- La licencia declarada es "other", sin texto de licencia detallado en la información disponible; conviene revisar la licencia de Hunyuan3D antes de cualquier uso comercial.
- No hay información sobre sesgos, tasas de alucinación ni calidad de las mallas generadas.
- El proyecto tiene cero descargas y cero likes, y no se ha validado de forma comunitaria.
- La generación requiere GPU CUDA; en CPU la app solo muestra un aviso.
- El despliegue como Space Gradio en CPU gratuito requiere cuenta PRO según la model card.
- No se documentan idiomas soportados, cuantizaciones ni formatos de pesos alternativos.
- El componente `core/` está pensado para aprendizaje y entrenamiento, no como modelo listo para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ali-the-great/native-3d-generator
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
