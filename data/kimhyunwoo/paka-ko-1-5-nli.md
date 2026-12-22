# kimhyunwoo/Paka-Ko-1.5-NLI

## Resumen

Paka-Ko-1.5-NLI es un modelo de clasificacion de texto en coreano obtenido mediante ajuste fino (fine-tuning) del modelo base klue/bert-base. Lo publica el usuario kimhyunwoo en Hugging Face y esta orientado a tareas de inferencia de relacion natural del lenguaje (NLI), es decir, determinar si una hipotesis se sigue, contradice o es neutral respecto a una premisa. El pipeline declarado es text-classification y el unico idioma soportado es el coreano (ko).

Arquitectonicamente es un transformer encoder de tipo BERT con 110.619.651 parametros, lo que corresponde a la configuracion base de BERT (12 capas, dimension oculta 768). El modelo se distribuye en formato safetensors con un tamano de repositorio de 0,4 GB y licencia CC-BY-SA-4.0. El acceso es restringido (gated): requiere aceptar las condiciones en Hugging Face antes de la descarga.

Su relevancia es acotada: se trata de un ajuste fino especializado y de nicho, con cero descargas y cero likes en el momento de la consulta, sin model card publica con detalles de entrenamiento ni resultados de evaluacion. Resulta util unicamente como componente de clasificacion NLI en coreano dentro de pipelines concretos, no como modelo generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base) |
| Parametros totales | 110.619.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de klue/bert-base; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de klue/bert-base, un encoder BERT base preentrenado sobre el corpus KLUE en coreano. Sobre esa base se ha realizado un ajuste fino para la tarea de clasificacion de texto, presumiblemente NLI segun el nombre del modelo (Paka-Ko-1.5-NLI). El dataset referenciado en las etiquetas es klue/klue, el benchmark coreano de comprension del lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste, el uso de tecnicas como RLHF o DPO (poco habituales en modelos encoder de clasificacion), hiperparametros, epocas ni procedimiento de validacion. Tampoco se documentan innovaciones tecnicas destacables. Toda la informacion disponible procede de los metadatos del Hub.

## Capacidades

- Clasificacion de texto en coreano mediante el pipeline text-classification.
- Inferencia de relacion natural del lenguaje (NLI): etiquetado de pares premisa-hipotesis como implicacion, contradiccion o neutralidad, segun el nombre del modelo.
- Codificacion contextual de secuencias en coreano gracias al preentrenamiento sobre KLUE.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue limitada al coreano; no se declaran otros idiomas.
- No se documentan modos especiales (thinking mode, audio, etc.).

## Casos de uso

- Clasificacion NLI en coreano: el modelo recibe pares de premisa e hipotesis y devuelve la relacion logica entre ellas; es adecuado porque ha sido ajustado especificamente sobre klue/bert-base para esta tarea.
- Filtrado de contenido contradictorio: en un sistema de verificacion de afirmaciones en coreano, el modelo puede marcar pares de frases como contradictorios antes de pasar a revision humana.
- Deteccion de implicacion en bases de conocimiento: extraer relaciones entre frases de documentos coreanos para construir grafos de conocimiento o enlazar entidades.
- Moderacion y coherencia de respuestas: comprobar si la respuesta de un sistema en coreano es consistente con la pregunta o el contexto proporcionado.
- Etiquetado automatico de pares de frases para entrenamiento: generar datos etiquetados de NLI en coreano que alimenten otros modelos de mayor tamano.
- Evaluacion de calidad de traduccion o parafraseo: comparar una frase original con su reformulacion en coreano y clasificar si preserva el significado (implicacion mutua) o lo altera.
- Componente en pipelines de recuperacion aumentada: puntuar si un fragmento recuperado implica la consulta del usuario en coreano antes de generar una respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,45 GB solo para pesos, mas overhead de activaciones; en fp16 aproximadamente 0,22 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, asi como en CPU.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G, A100 o H100, aunque el modelo es lo bastante pequeno para ejecutarse en equipos modestos.
- Opciones de despliegue: transformers (pipeline text-classification), TorchServe, ONNX Runtime, Triton Inference Server, FastAPI con transformers; no se documenta soporte GGUF ni llama.cpp (formato encoder BERT, no pensado para esos runtimes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paka-Ko-1.5-NLI | 110,6 M | no disponible | Clasificacion NLI en coreano | CC-BY-SA-4.0 | Gated en Hugging Face |
| klue/bert-base | 110,6 M | 512 tokens (estandar BERT) | Modelo base preentrenado en coreano | Apache-2.0 (segun el modelo base) | Publico en Hugging Face |
| klue/roberta-base | ~110 M | 512 tokens | Modelo base preentrenado en coreano | Apache-2.0 (segun el modelo base) | Publico en Hugging Face |

La comparativa se limita al modelo base del que deriva y a un encoder coreano alternativo; no se dispone de datos de rendimiento del modelo ajustado para comparar metricas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que anade friccion a la integracion.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia (copyleft), lo que puede condicionar productos propietarios.
- Cero descargas y cero likes: no hay evidencia publica de uso ni validacion por la comunidad.
- Ausencia de model card detallada: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que dificulta evaluar su fiabilidad.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si riesgo de clasificaciones erroneas en NLI por sesgos del dataset KLUE y del ajuste fino.
- Idioma limitado al coreano: no debe usarse con textos en otros idiomas.
- Longitud de contexto no documentada; se asume la del BERT base, lo que limita el procesamiento de documentos largos sin troceado previo.
- No apto para generacion de texto, razonamiento multi-paso ni tareas de agente.

## Enlaces

- Hugging Face: https://huggingface.co/kimhyunwoo/Paka-Ko-1.5-NLI
- Modelo base: https://huggingface.co/klue/bert-base
- Dataset referenciado: https://huggingface.co/datasets/klue/klue
