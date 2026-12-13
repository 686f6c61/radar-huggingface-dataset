# IvmeLabs/Ivme4-Koyot-Preview

## Resumen

Ivme4-Koyot-Preview es un modelo publicado por IvmeLabs en Hugging Face bajo un repositorio de acceso restringido (gated), lo que obliga a aceptar condiciones antes de poder descargar los pesos. El repositorio tiene un tamano de 3,3 GB, lo que sugiere un modelo de escala media (probablemente en el rango de 3.000 a 8.000 millones de parametros segun la cuantizacion incluida), aunque no se ha publicado informacion oficial sobre la arquitectura ni el numero exacto de parametros.

La informacion disponible en la model card es practicamente inexistente: no se declara licencia, no se especifican idiomas soportados, no hay pipeline asignado y no se documentan capacidades ni datos de entrenamiento. El nombre "Preview" indica que se trata de una version preliminar o en fase de evaluacion, y el sufijo "Koyot" no aporta informacion tecnica verificable.

Por tanto, esta ficha se limita a reflejar los datos objetivos del repositorio y marca explicitamente como "no disponible" todo aquello que no ha sido publicado. Cualquier uso en produccion requeriria contactar con IvmeLabs o consultar documentacion adicional fuera de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repo de 3,3 GB, escala estimada media) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 3,3 GB, compatible con safetensors o GGUF, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer denso, MoE, SSM o hibrido). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning.

Tampoco se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, modos de razonamiento extendido, etc.). El unico dato objetivo es el tamano del repositorio (3,3 GB), que es coherente con un modelo de escala media cuantizado o con pesos en precision reducida, pero no permite inferir la arquitectura.

## Capacidades

- No se han documentado capacidades oficiales en la informacion disponible.
- No consta soporte de tool calling ni function calling.
- No consta soporte de agentes ni razonamiento multi-paso.
- No se especifican capacidades multilingues.
- No se confirma la existencia de modo de razonamiento extendido, vision, audio ni otras capacidades especiales.

## Casos de uso

Dado que no se han publicado capacidades ni especificaciones, no es posible recomendar casos de uso concretos con garantias. A modo orientativo, y solo si la documentacion adicional del autor lo confirma, podria plantearse para:

- Experimentacion e investigacion: evaluar el modelo en tareas controladas antes de considerar cualquier uso productivo, dado su caracter de "Preview".
- Pruebas de integracion en pipelines de inferencia: verificar compatibilidad con vLLM, llama.cpp u Ollama una vez descargados los pesos.
- Evaluacion comparativa interna: medir su rendimiento frente a modelos de escala similar en tareas propias de la organizacion.
- Prototipado de asistentes conversacionales: solo tras validar la calidad y los sesgos con datos propios.
- Generacion de codigo en entornos de prueba: unicamente si la documentacion del autor confirma dicha capacidad.
- Fine-tuning experimental: si la licencia (no disponible) lo permite y el formato de pesos es compatible.

En todos los casos, la ausencia de licencia y de especificaciones hace imprescindible contactar con IvmeLabs antes de cualquier uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 3,3 GB, lo que sugiere que la inferencia podria caber en GPUs de consumo con 8-16 GB de VRAM si se usa cuantizacion de 4-8 bits, pero no hay confirmacion oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; probablemente si en RTX 3060/4060 o superiores si el modelo es de escala media y se cuantiza, pero es una estimacion no verificada.
- Opciones de despliegue: no documentadas. Habria que comprobar compatibilidad con llama.cpp, Ollama, vLLM o TGI tras la descarga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Al no conocerse parametros, contexto, licencia ni rendimiento, no es posible establecer una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre entrenamiento, datos, sesgos ni evaluaciones.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la evaluacion y al despliegue automatizado.
- Estado "Preview": probablemente inestable o incompleto; no recomendado para produccion sin validacion exhaustiva.
- Riesgo elevado de alucinacion y sesgos desconocidos al no existir documentacion de alineacion.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas.
- Sin benchmarks publicados: imposible estimar calidad relativa frente a alternativas conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/IvmeLabs/Ivme4-Koyot-Preview
