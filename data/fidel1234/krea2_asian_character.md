# fidel1234/Krea2_Asian_Character

## Resumen

Krea2_Asian_Character es un LoRA (Low-Rank Adaptation) de generacion de imagenes publicado por el usuario fidel1234, disenado para adaptar los modelos base Krea-2-Raw y Krea-2-Turbo hacia representaciones de personajes de etnia asiatica, con especial enfasis en rasgos japoneses. No es un modelo independiente: es un adaptador que se aplica sobre los checkpoints de difusion de Krea 2 para orientar el estilo y la fidelidad etnica de las figuras generadas sin necesidad de reentrenar el modelo base.

El adaptador se ha entrenado con AI-Toolkit sobre Krea2 raw, con un dataset seleccionado manualmente que combina planos cortos, medios, cuerpo entero y distintos angulos, lo que permite controlar el encuadre y la perspectiva. El repositorio agrupa 200 variantes de LoRA (unos 52,7 GB en total) con imagenes de muestra asociadas que incrustan el flujo de trabajo y la palabra de activacion en sus metadatos. Acumula mas de 1,1 millones de descargas en Hugging Face, lo que lo situa entre los adaptadores de personaje mas utilizados del ecosistema Krea 2.

Su relevancia actual radica en que ofrece una licencia MIT combinada con la compatibilidad con los checkpoints raw y turbo de Krea 2, permitiendo integrar el adaptador en flujos de ComfyUI o en pipelines con la libreria diffusers tanto en entornos de prototipado como de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion Krea 2 |
| Parametros totales | no disponible (adaptador; el tamaño del repo es de 52,7 GB para el conjunto de 200 LoRA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de generacion de imagen) |
| Licencia | MIT (sujeta ademas a la Krea 2 Community License Agreement y la Acceptable Use Policy del modelo base) |
| Formato de pesos | safetensors (libreria diffusers) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | krea/Krea-2-Raw y krea/Krea-2-Turbo |
| Framework de entrenamiento | AI-Toolkit |
| Peso recomendado | 0,8 - 1,0 |
| Pasos de inferencia recomendados | 20 - 30 |
| Numero de LoRA en el repo | 200 |
| Fecha de creacion | 21 de septiembre de 2026 |
| Ultima actualizacion | 25 de diciembre de 2026 |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA, que congela los pesos del modelo de difusion base e introduce matrices de bajo rango entrenables en determinadas capas de atencion. Al aplicarse sobre Krea-2-Raw o Krea-2-Turbo, modifica la distribucion de rasgos faciales, tonos de piel y proporciones corporales hacia representaciones de personajes asiaticos sin alterar la arquitectura subyacente del modelo de difusion.

El entrenamiento se realizo con AI-Toolkit partiendo de Krea2 raw. El dataset fue curado manualmente e incluye una mezcla equilibrada de planos cortos, planos medios, cuerpo entero y distintos angulos de camara, lo que aporta versatilidad en el encuadre y control de perspectiva. La model card no detalla el numero de imagenes, los tokens o los hiperparametros de entrenamiento, y tampoco menciona tecnicas de RLHF o DPO, ya que se trata de un modelo generativo de imagen. Cada archivo LoRA se acompana de una imagen de muestra con el mismo nombre que incrusta en sus metadatos el flujo de trabajo, los parametros de generacion y la palabra de activacion correspondiente.

## Capacidades

- Generacion de imagenes de personajes de etnia asiatica, con enfasis en rasgos japoneses.
- Control de encuadre y perspectiva: planos cortos, medios, cuerpo entero y distintos angulos.
- Compatibilidad con los checkpoints Krea2 raw y turbo mediante ComfyUI.
- Integracion con la libreria diffusers de Hugging Face.
- Recuperacion automatica de parametros y palabra de activacion arrastrando la imagen de muestra a la interfaz de generacion.
- Aplicacion modular: el peso del adaptador puede ajustarse entre 0,8 y 1,0 para modular la intensidad del estilo.
- No soporta tool calling, agentes, razonamiento multimodal ni capacidades de audio o vision; es exclusivamente un modelo de sintesis de imagen.

## Casos de uso

- Creacion de personajes para videojuegos: el LoRA permite generar hojas de personaje consistentes en distintos planos (retrato, medio y cuerpo entero) con rasgos asiaticos definidos, lo que acelera la produccion de concept art.
- Ilustracion editorial y comic: la mezcla de encuadres del dataset facilita generar viñetas con personajes coherentes entre planos, manteniendo la fidelidad etnica en toda la pagina.
- Prototipado de contenido para marketing: permite generar imagenes de modelos o figuras asiaticas en distintos formatos (producto con modelo, retratos, cuerpo entero) antes de contratar sesiones fotograficas.
- Generacion de avatares y retratos para aplicaciones: al soportar planos cortos y control de angulo, el adaptador resulta adecuado para crear avatares estilizados con rasgos etnicos coherentes.
- Flujos de trabajo en ComfyUI: la imagen de muestra con workflow y palabra de activacion incrustados permite reproducir rapidamente generaciones con parametros recomendados (20-30 pasos, peso 0,8-1,0) en entornos de investigacion o produccion.
- Experimentacion en investigacion de adaptadores LoRA: al ser un repositorio con 200 variantes y licencia MIT, sirve como referencia para estudiar como distintos LoRA modifican un mismo modelo base de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas u otras) ni comparaciones con adaptadores similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; depende del modelo base Krea 2 y de la cuantizacion empleada. Cada archivo LoRA individual es ligeramente superior al checkpoint base (el repo completo con 200 LoRA ocupa 52,7 GB).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada; al ser un LoRA sobre un modelo de difusion, debe considerarse la VRAM exigida por el checkpoint base Krea 2.
- Opciones de despliegue: ComfyUI (raw y turbo) y la libreria diffusers de Hugging Face, segun la model card.
- Latencia y throughput estimados: no disponibles. Los parametros de inferencia recomendados por el autor son 20-30 pasos con un peso de adaptador de 0,8-1,0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros adaptadores LoRA de personaje ni modelos comparables con datos de parametros, contexto o rendimiento que permitan una comparativa rigurosa.

| Modelo | Base | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Krea2_Asian_Character (fidel1234) | Krea-2-Raw / Krea-2-Turbo | LoRA | MIT (+ licencia Krea 2) | Hugging Face, diffusers |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador esta entrenado principalmente con rasgos asiaticos, especialmente japoneses, por lo que puede homogeneizar rostros y estilos dentro de esa categoria etnica.
- Riesgo de alucinacion: como todo modelo de generacion de imagen por difusion, puede producir anatomias incorrectas, artefactos en manos, rostros o fondos, y representaciones poco fieles a la realidad.
- Limitaciones de contexto o idioma: no aplica al tratarse de un modelo de sintesis de imagen; no se documentan idiomas soportados.
- Restricciones de licencia: aunque el adaptador es MIT, su uso obliga a cumplir tambien la Krea 2 Community License Agreement y la Acceptable Use Policy del modelo base.
- Uso responsable: la model card advierte explicitamente de no generar contenido enganoso, danino o no consentido sobre las personas representadas; la responsabilidad recae en el usuario.
- Sin datos de evaluacion: no existen benchmarks publicados que respalden el rendimiento del adaptador frente a alternativas.
- Dependencia del modelo base: el adaptador solo funciona correctamente sobre Krea-2-Raw y Krea-2-Turbo; su comportamiento con otros checkpoints no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fidel1234/Krea2_Asian_Character
- Visor de muestras (Space): https://huggingface.co/spaces/fidel1234/Krea2_Asian_Character_Showcase
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Imagen de muestra destacada: https://cdn-uploads.huggingface.co/production/uploads/6976c9f5ed83a19aef9c76ba/CG6YPB27oaSv2jcx9LiXW.png
