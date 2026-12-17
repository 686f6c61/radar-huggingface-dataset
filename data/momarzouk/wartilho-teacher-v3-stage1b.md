# MoMarzouk/Wartilho-Teacher-V3-Stage1B

## Resumen

Wartilho-Teacher-V3-Stage1B es un modelo de verificacion de Tajweed (reglas de recitacion coranica) desarrollado por el usuario MoMarzouk. Se trata de un checkpoint congelado de una linea base ("Frozen Paper Baseline E2") correspondiente al paso 8.000 de entrenamiento, que combina un cabezal CTC con un prior de etiquetas y una red BiGRU con resolucion temporal de 10 ms. El modelo esta orientado a la evaluacion automatica de la pronunciacion y aplicacion de reglas de Tajweed en recitacion del Coran en arabe.

Su relevancia es limitada en el ecosistema general: se trata de un artefacto de investigacion muy especializado, con cero descargas y cero likes en el momento de la consulta, y el propio autor indica en la model card que ha sido superado por una version posterior (Wartilho-Teacher-V4, V4.1-WaqfV2). El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

La informacion publica disponible es muy escasa: no se detallan parametros, arquitectura completa, datos de entrenamiento ni idiomas soportados mas alla de las etiquetas de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: cabezal CTC con prior de etiquetas + BiGRU (resolucion temporal de 10 ms) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiquetas: arabic) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamano del repo: ~0,1 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como una linea base hibrida de verificacion de Tajweed compuesta por un mecanismo CTC con prior de etiquetas ("Label-Prior CTC") y una BiGRU con paso temporal de 10 ms. Se trata de un checkpoint congelado en el paso 8.000 de entrenamiento, etiquetado como "Frozen Paper Baseline E2". No se especifica el numero de parametros, la composicion del dataset, el numero de tokens de audio ni si se emplearon tecnicas de ajuste como RLHF o DPO.

El autor reporta metricas de validacion sobre el conjunto `val_diverse`: Macro AUC de 0,9716 en el ambito "Studio" y 0,9436 en el ambito "Phone". No se detalla la metodologia de evaluacion ni el tamano de dichos conjuntos. La model card indica explicitamente que este modelo ha sido superado por Wartilho-Teacher-V4 (V4.1-WaqfV2).

## Capacidades

- Verificacion de reglas de Tajweed en recitacion coranica en arabe, segun la descripcion del autor.
- Clasificacion/evaluacion a nivel de "Studio" y "Phone" (dos dominios de audio distintos).
- Procesamiento de audio con resolucion temporal de 10 ms mediante la BiGRU.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla de la etiqueta "arabic".
- No se documentan modos especiales (thinking, vision, audio generativo, etc.).

## Casos de uso

- Evaluacion automatica de recitacion coranica: el modelo puede puntuar la aplicacion de reglas de Tajweed sobre audio de recitacion, usando el cabezal CTC y la BiGRU para alinear la prediccion con la senal de audio a 10 ms.
- Herramientas de aprendizaje para estudiantes de Coran: integrado en una aplicacion de practica, permitiria dar retroalimentacion sobre errores de pronunciacion o reglas de Tajweed en tiempo casi real.
- Control de calidad en plataformas de contenido coranico: verificacion previa de grabaciones antes de su publicacion, comparando el audio contra las reglas esperadas.
- Investigacion en reconocimiento de voz arabe especializado: como linea base reproducible (checkpoint congelado en el paso 8.000) para comparar nuevas arquitecturas de verificacion de Tajweed.
- Evaluacion comparativa de modelos de Tajweed: el modelo sirve como referencia ("baseline") frente a versiones posteriores como Wartilho-Teacher-V4, gracias a sus metricas reportadas de Macro AUC.
- Clasificacion de dominio de audio (Studio vs Phone): el modelo reporta metricas separadas para ambos dominios, lo que permite usarlo para analizar el impacto de la calidad de grabacion en la verificacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro AUC (`val_diverse`, Studio) | 0,9716 |
| Macro AUC (`val_diverse`, Phone) | 0,9436 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de aproximadamente 0,1 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU consumer, aunque no se confirma el formato de pesos.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es plausible su ejecucion en GPU consumer (por ejemplo, RTX 3060 o superiores), pero no hay datos oficiales.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al tratarse de un modelo de audio hibrido CTC+BiGRU, es probable que requiera un entorno de inferencia personalizado (PyTorch), aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wartilho-Teacher-V3-Stage1B | no disponible | no disponible | Macro AUC 0,9716 (Studio) / 0,9436 (Phone) | MIT | Hugging Face |
| Wartilho-Teacher-V4 (V4.1-WaqfV2) | no disponible | no disponible | no disponible (indicado como sucesor) | no disponible | Hugging Face (referenciado) |
| Alternativas de verificacion de Tajweed | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de otros modelos comparables de verificacion de Tajweed en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo superado: el propio autor indica que ha sido reemplazado por Wartilho-Teacher-V4 (V4.1-WaqfV2); no se recomienda su uso en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- Informacion tecnica incompleta: no se especifican parametros, contexto, formato de pesos ni datos de entrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de verificacion/clasificacion de audio, pero no se documenta su comportamiento fuera de dominio.
- Limitaciones de idioma: solo se etiqueta "arabic"; no se documenta soporte para otros idiomas ni variantes dialectales.
- Restricciones de licencia: MIT permite uso comercial, pero al ser un checkpoint de investigacion sin documentacion de datos de entrenamiento, conviene revisar la procedencia de los datos de audio antes de un uso comercial.
- Caveat para produccion: la model card no documenta requisitos de inferencia ni formato de entrada/salida, lo que dificulta su integracion sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/MoMarzouk/Wartilho-Teacher-V3-Stage1B
- Modelo sucesor referenciado: MoMarzouk/Wartilho-Teacher-V4 (V4.1-WaqfV2), en Hugging Face (URL no proporcionada en la informacion disponible).
