# CosmicCrafter/contemporary-impasto-krea2-lora

## Resumen

Contemporary Impasto es un LoRA de estilo para el modelo generativo de imagen Krea 2, publicado por el usuario CosmicCrafter el 18 de diciembre de 2026. Su propósito es empujar los resultados de Krea 2 hacia un registro pictórico contemporáneo: impasto espeso, pinceladas de espátula y bloques de color saturados, imitando el tratamiento compartido por pintores coloristas actuales en lugar de reproducir la obra de un único artista.

El adaptador tiene un tamaño de repositorio de 0,2 GB, se entrena sobre el modelo base krea/Krea-2-Raw y se distribuye bajo la Krea 2 Community License. Es un LoRA de tipo "triggerless": no requiere palabra de activación y el estilo se adhiere por sí solo a fuerza 1.0, aunque la model card insiste en nombrar explícitamente el medio pictórico en el prompt para evitar que el prior fotorrealista del modelo base se imponga.

Su relevancia es acotada pero clara: demuestra una práctica de entrenamiento cuidadosa (dataset limpiado con MAT-inpainting para eliminar firmas de artistas, batería de verificación de 39 imágenes y un conjunto de falsificación sin trigger de 16 imágenes) y documenta de forma transparente los modos de fallo, como la aparición ocasional de firmas pintadas en las esquinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base de difusion generativa de imagen |
| Parametros totales | no disponible (el repo ocupa 0,2 GB; no se detalla el rango ni el numero de parametros del adaptador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; el texto de los prompts se procesa mediante el codificador de texto del base) |
| Licencia | krea-2-community-license (https://www.krea.ai/license) |
| Formato de pesos | no disponible en la informacion proporcionada |

## Arquitectura y entrenamiento

El adaptador es un LoRA de estilo diseñado para inyectarse en Krea 2, el modelo generativo de imagen de Krea. La model card no detalla la arquitectura interna del adaptador (rango, módulos objetivo ni si afecta tanto al bloque UNet/diT como al codificador de texto), pero sí indica que la fuerza recomendada aplica a "model + clip", lo que sugiere que se entrena sobre ambos componentes.

En cuanto al entrenamiento, se utilizaron 110 imágenes muestreadas de 11 pintores contemporáneos de impasto y colorismo. El dataset se pasó por MAT-inpainting para eliminar firmas y marcas de agua incrustadas; la versión 1 del entrenamiento había aprendido a generar firmas en las esquinas a partir de fuentes contaminadas, y la versión 2 corrige ese comportamiento. El entrenamiento se realizó durante 2500 pasos con Krea 2 usando ai-toolkit. La verificación se hizo con una batería diversa de 39 imágenes y un conjunto de falsificación sin trigger de 16 imágenes.

Un detalle técnico relevante: el adaptador es "triggerless" por diseño, y la model card advierte explícitamente de no usar el token `vxb7q` en los prompts, ya que el modelo base lo renderiza como glifos pintados (un prior del base, no un artefacto del entrenamiento).

## Capacidades

- Aplicación de un estilo pictórico de impasto contemporáneo sobre sujetos arbitrarios: pinceladas de espátula, empaste grueso y color saturado.
- Ajuste fino de intensidad del estilo: 1.0 por defecto, 0.4-0.7 para un registro clásico suave, 1.2-1.3 para impasto expresionista pesado.
- Sensibilidad al registro: la model card reporta que el modelo cambia correctamente a un registro plano para prompts de pop-art o suprematismo y a un realismo liso para bodegones de maestros holandeses, en lugar de aplicar un filtro único.
- Cobertura de sujetos verificada en la batería de 39 imágenes: retratos macro, impresionismo, arte moderno, brutalismo, paisaje, fauna y ciencia ficción, todos pintados cuando se indica el medio.
- Compatibilidad con Krea 2 Turbo: sampler er_sde, scheduler simple, 8 pasos, CFG 1.0, negativo vacío (Turbo lo ignora).
- Capacidad de seguir instrucciones de estilo en el prompt, como añadir "unsigned artwork" para suprimir las firmas pintadas.

## Casos de uso

- Generación de ilustración editorial con estética de pintura al óleo contemporánea: prefijando "oil painting, impasto brushwork" y el sujeto deseado, el LoRA produce imágenes con empaste y color saturado adecuadas para portadas de revista o cabeceras de sección.
- Concept art para proyectos de animación o videojuegos: la cobertura de sujetos verificada (brutalismo, fauna, ciencia ficción, paisaje) permite explorar direcciones visuales pictóricas coherentes sin cambiar de modelo base.
- Series temáticas de obra gráfica: la fuerza ajustable entre 0.4 y 1.3 permite generar variaciones de una misma serie con distinto grado de expresividad, útil para láminas, cartelería o merchandising.
- Prototipado de estilo para estudios de diseño: la documentación de tasas de fallo (26% de prompts sin indicación de medio que escapan a fotorrealismo; 0% con indicación) permite al equipo diseñar plantillas de prompt fiables antes de pasar a producción.
- Filtrado estilístico en pipelines de generación por lotes: al ser triggerless y funcionar a fuerza 1.0 con un prefijo fijo, se integra sin cambios en flujos que ya usen Krea 2 Turbo con 8 pasos y CFG 1.0.
- Experimentación artística personal con modelos open source: el LoRA es ligero (0,2 GB) y se puede aplicar sobre el base en entornos de consumo, lo que facilita probar el estilo en una GPU doméstica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La model card incluye únicamente métricas internas de verificación:

| Prueba | Resultado |
|---|---|
| Prompts sin indicacion de medio que escapan a fotorrealismo | ~26% (bateria de 39 imagenes) |
| Prompts con indicacion de medio que cambian a pintura | 11/11 (100%) a fuerza 1.0 |
| Aparicion de firmas pintadas en las esquinas | ~7,7% de los renders |
| Conjunto de falsificacion sin trigger | 16 imagenes |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Krea 2 y del formato de pesos, no del adaptador.
- GPU recomendadas: no disponible. El adaptador en sí ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base completo.
- Cabe en GPU de consumo: no se puede confirmar sin conocer los requisitos del base Krea 2.
- Opciones de despliegue: la model card menciona ai-toolkit para el entrenamiento y ajustes de sampler/scheduler propios de Krea 2 Turbo; no se detallan opciones de despliegue como vLLM, llama.cpp u Ollama (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre otros LoRA de estilo para Krea 2 en la información proporcionada. Como referencia estructural, un LoRA de estilo de este tipo se compara habitualmente con adaptadores equivalentes para otros modelos de difusion (por ejemplo, LoRA de estilo para SDXL o Flux), pero no hay datos en la fuente que permitan una comparación concreta de parámetros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Contemporary Impasto (Krea 2 LoRA) | no disponible (repo 0,2 GB) | no aplica | krea-2-community-license | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el estilo se ha entrenado sobre obras de artistas vivos; la model card recomienda tratar las salidas en consecuencia.
- Riesgo de alucinacion: no aplica en el sentido de un LLM, pero existe un modo de fallo documentado: ~7,7% de renders emiten una firma cursiva pintada en la esquina, un prior de género ("las pinturas se firman"). Se mitiga con "unsigned artwork" en el prompt o recortando/inpintando.
- Fuga a fotorrealismo: sin indicar el medio pictórico en el prompt, ~26% de los prompts con sujetos de inclinación fotográfica escapan al prior fotorrealista del base. Sujetos como arquitectura, fauna en acción, macro y neón requieren la indicación explícita.
- Token prohibido: no usar `vxb7q` en los prompts; el base lo renderiza como glifos pintados.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); la información sobre idiomas de los prompts no está disponible.
- Restricciones de licencia: Krea 2 Community License, con enlace a https://www.krea.ai/license; no se detallan en la información proporcionada las condiciones exactas para uso comercial.
- Caveat para producción: los ajustes recomendados (er_sde, simple, 8 pasos, CFG 1.0, negativo vacío) son específicos de Krea 2 Turbo; usar otro sampler o más pasos puede alterar el comportamiento del estilo.

## Enlaces

- Hugging Face: https://huggingface.co/CosmicCrafter/contemporary-impasto-krea2-lora
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
- Licencia: https://www.krea.ai/license
