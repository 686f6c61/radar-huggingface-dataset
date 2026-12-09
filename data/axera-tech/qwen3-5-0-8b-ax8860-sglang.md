# AXERA-TECH/Qwen3.5-0.8B-AX8860-SGLang

## Resumen

AXERA-TECH/Qwen3.5-0.8B-AX8860-SGLang es un artefacto publicado en Hugging Face por AXERA-TECH que, por su identificador, corresponde a una adaptacion del modelo Qwen3.5 de 0.8B de parametros orientada al acelerador AX8860 de Axera y empaquetada para su uso con SGLang. El nombre del repositorio combina tres elementos: la familia de modelos Qwen3.5, el chip AX8860 y el motor de inferencia SGLang, lo que sugiere un trabajo de integracion y despliegue mas que un modelo entrenado desde cero.

La model card publicada no aporta informacion tecnica: unicamente declara la licencia BSD-3-Clause. No se detallan arquitectura, datos de entrenamiento, capacidades ni resultados de evaluacion. El repositorio no registra descargas ni interacciones en el momento de la consulta, y no consta pipeline asociado.

Por tanto, esta ficha se limita a documentar lo que es verificable a partir de los metadatos disponibles y a marcar como "no disponible" todo aquello que la fuente no especifica. Cualquier dato sobre rendimiento, cuantizacion o requisitos de hardware debe confirmarse directamente en el repositorio antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 0.8B (segun el identificador del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (el sufijo SGLang sugiere artefactos compatibles con ese motor, sin confirmar) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la model card. Por el identificador se infiere que el punto de partida es un modelo de la familia Qwen3.5 con aproximadamente 0.8 mil millones de parametros, pero no se confirma si se trata de un transformer denso, de una variante con atencion hibrida ni de ninguna otra configuracion.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados, el uso de RLHF o DPO, ni sobre el procedimiento de adaptacion al acelerador AX8860. El sufijo "SGLang" apunta a una integracion con el runtime de inferencia SGLang, pero la model card no describe el formato de los pesos ni los cambios aplicados al modelo original.

## Capacidades

- No se documentan capacidades especificas en la model card.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso.
- No se especifican capacidades multilingues.
- No se indica si existe modo de razonamiento extendido, vision o audio.
- La unica capacidad inferible del identificador es la generacion de texto propia de la familia Qwen3.5, sin confirmacion por parte del autor.

## Casos de uso

- Despliegue en hardware Axera AX8860: el artefacto esta pensado para ejecutar el modelo en este acelerador con el runtime SGLang; seria el escenario principal si se dispone de dicha plataforma.
- Pruebas de integracion de SGLang: util para validar pipelines de inferencia con SGLang antes de escalar a modelos mayores de la misma familia.
- Evaluacion de modelos pequenos en entornos embebidos: con 0.8B de parametros, el modelo puede servir para medir latencia y consumo en dispositivos con recursos limitados, siempre que se confirme la compatibilidad del artefacto.
- Prototipado de asistentes conversacionales ligeros: si el modelo conserva las capacidades del Qwen3.5 base, podria emplearse en tareas de generacion de texto de baja complejidad, previa validacion.
- Generacion de texto en el borde (edge computing): el tamano reducido permite plantear despliegues en dispositivos sin GPU dedicada, sujeto a la disponibilidad de tooling para AX8860.
- Referencia para adaptaciones de otros modelos a AX8860: el repositorio puede servir como ejemplo de empaquetado de pesos para este acelerador, aunque la documentacion publicada es minima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa, un modelo denso de 0.8B en FP16 requiere del orden de 1.6 GB solo para los pesos, pero no se confirma la precision ni el formato del artefacto.
- GPU recomendadas: no disponibles. El identificador apunta al acelerador AX8860 de Axera, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: SGLang segun el identificador; no se documentan otras alternativas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no ofrece datos de rendimiento ni especificaciones que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no contiene informacion tecnica: no se puede verificar arquitectura, contexto, cuantizacion ni capacidades sin consultar el repositorio o al autor.
- El repositorio no registra descargas ni interacciones, lo que reduce la evidencia de uso en la comunidad.
- No se confirma que el artefacto sea compatible con GPU convencionales; el identificador sugiere dependencia del hardware AX8860.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones del modelo base Qwen3.5, que puede tener su propia licencia.
- No se especifican limitaciones de idioma ni de longitud de contexto.
- Para produccion, es imprescindible validar el formato de pesos y el procedimiento de carga antes de integrar el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.5-0.8B-AX8860-SGLang
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
