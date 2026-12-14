# jafarahmadi/ava-negar-v1

## Resumen

Ava Negar v1 es un modelo de generacion de texto basado en la arquitectura T5, desarrollado por el usuario jafarahmadi y publicado en Hugging Face bajo licencia Apache 2.0. Con aproximadamente 19 millones de parametros, es un modelo compacto especializado en tareas de grafema-a-fonema (G2P) y diacritizacion para persa (farsi), concebido como componente de pipelines de sintesis de voz (TTS). Su funcion principal es transformar texto persa escrito en su representacion fonetica o con diacriticos completos, un paso critico para que los sistemas TTS produzcan una pronunciacion correcta en un idioma cuya escritura omite vocales cortas.

El modelo se distribuye en formato safetensors a traves de la libreria transformers y esta etiquetado para text-generation-inference, lo que permite desplegarlo con endpoints compatibles. Su tamano reducido (repo de 0,1 GB) lo hace adecuado para entornos con recursos limitados, aunque su acceso esta restringido y requiere aceptar las condiciones en Hugging Face antes de descargarlo.

Es relevante ahora porque cubre una necesidad especifica y poco atendida: la conversion precisa de texto persa a fonemas para TTS de calidad. Al ser un modelo pequeno y de licencia permisiva, puede integrarse en aplicaciones de sintesis de voz sin los costes computacionales de modelos genericos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parametros totales | 19.072.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5, un transformer encoder-decoder disenado originalmente para tareas de text-to-text. Esta estructura es adecuada para G2P y diacritizacion, ya que ambas tareas pueden formularse como transformaciones secuencia-a-secuencia: el texto persa de entrada se mapea a una secuencia fonetica o a una version con diacriticos. Con 19 millones de parametros, corresponde a una configuracion tipo T5-small o similar, optimizada para eficiencia en lugar de capacidad generativa general.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card no proporciona estos datos en la informacion disponible.

## Capacidades

- Conversion grafema-a-fonema (G2P) para texto persa, generando representaciones foneticas a partir de la escritura.
- Diacritizacion de texto persa, anadiendo vocales cortas y marcas que la escritura estandar omite.
- Generacion de texto secuencia-a-secuencia mediante la pipeline text2text-generation.
- Integracion en pipelines de sintesis de voz (TTS) como modulo de preprocesamiento linguistico.
- Soporte de despliegue mediante text-generation-inference y endpoints compatibles.
- Capacidad multilingue limitada al persa (farsi); no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Preprocesamiento para TTS en persa: el modelo convierte texto escrito en fonemas, permitiendo que un sintetizador de voz genere pronunciaciones correctas de palabras cuya vocalizacion no es explicita en la escritura.
- Diacritizacion de corpus persas: se puede usar para enriquecer textos con vocales cortas, mejorando la legibilidad o sirviendo como datos de entrenamiento para otros modelos de procesamiento del lenguaje.
- Sistemas de lectura asistida: integrado en aplicaciones que ayudan a lectores principiantes o a personas con dificultades, anadiendo diacriticos que facilitan la pronunciacion.
- Localizacion de asistentes de voz: como componente de un pipeline mayor para asistentes conversacionales en persa, encargado de la normalizacion fonetica antes de la sintesis.
- Investigacion en fonetica computacional: modelo de referencia ligero para experimentos de G2P y diacritizacion en persa, facil de ejecutar en hardware modesto.
- Generacion de datasets foneticos: produccion automatizada de pares texto-fonema para entrenar o evaluar otros sistemas de TTS o reconocimiento de voz.
- Educacion de idiomas: apoyo a herramientas de aprendizaje del persa que muestran la pronunciacion fonetica de palabras y frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (19 millones de parametros); menos de 500 MB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior ofrece margen de sobra. Tambien puede ejecutarse en CPU con latencia aceptable.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 o integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (Python), text-generation-inference, endpoints compatibles de Hugging Face; no se documenta soporte explicito para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera latencia de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ava Negar v1 | 19 M | no disponible | G2P y diacritizacion persa | Apache 2.0 | Gated en Hugging Face |
| T5-small (base) | 60 M | 512 tokens | Text-to-text generico | Apache 2.0 | Publico |
| Modelos G2P persas especializados | no disponible | no disponible | G2P persa | variable | no disponible |

No se dispone de informacion sobre modelos comparables especificos de G2P persa con los que contrastar rendimiento. La comparacion con T5-small se incluye solo como referencia arquitectonica y de tamano.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face, lo que anade un paso burocratico antes de su uso.
- Idiomas: soporta unicamente persa (fa); no es adecuado para otras lenguas.
- Sesgos: no se documentan sesgos conocidos, pero al entrenarse presumiblemente con corpus persas puede reflejar sesgos dialectales o de registro de esos datos.
- Alucinacion: como modelo generativo, puede producir fonemas o diacriticos incorrectos en palabras poco frecuentes, nombres propios o neologismos; se recomienda validacion en produccion.
- Contexto: se desconoce la longitud maxima de contexto, lo que limita la planificacion para entradas largas.
- Documentacion escasa: no hay datos publicados sobre entrenamiento, benchmarks ni limites tecnicos, lo que dificulta evaluar su calidad antes de integrarlo.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un modelo gated conviene revisar las condiciones especificas del autor en Hugging Face.
- Madurez: con cero descargas y cero likes en el momento de la consulta, no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jafarahmadi/ava-negar-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
