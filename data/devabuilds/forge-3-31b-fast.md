# devabuilds/forge-3.31B-fast

## Resumen

forge-3.31B-fast es un modelo derivado de tipo texto publicado por el usuario devabuilds en Hugging Face. Segun su model card, parte del checkpoint torchcast-ai/torchcast-decision-4b (revision 492bfb19662f3c6e601cc9c4bd2911ac95609ed4) y ha sido modificado por un proceso que el autor denomina "Decision Forge": eliminacion de ocho bloques del decodificador, retirada del vision tower y de la cabeza de lenguaje completa, fusion de dos adaptadores entrenados en BF16, inversion del menu de eleccion y ajuste de calibracion de confianza. El resultado declara 3.307.866.304 parametros, incluida la "decision readout".

El modelo no es un generador de texto general: segun la model card, computa unicamente la consulta de decision final en el ultimo bloque y solo admite peticiones de texto individuales. Se distribuye como un paquete autonomo que incluye la libreria Torchcast para renderizado y atencion, y se ejecuta mediante un script `standalone.py` que consume lineas JSONL con los campos `id`, `state` y `question`.

La relevancia de esta ficha es acotada: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas indicados, y con requisitos de hardware especificos (Triton y GPU CUDA compatible). No debe confundirse con un LLM conversacional: su proposito declarado es la prediccion de elecciones con calibracion de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de torchcast-decision-4b con ocho bloques de decodificador eliminados; incluye libreria Torchcast para renderizado y atencion; usa flash-linear-attention y causal-conv1d |
| Parametros totales | 3.307.866.304 (incluida la decision readout) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 tras la fusion de adaptadores) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a LICENSE y NOTICE del modelo base, sin detallar terminos) |
| Formato de pesos | safetensors (con SHA256SUMS para verificacion) |

## Arquitectura y entrenamiento

La arquitectura es una modificacion estructural del modelo torchcast-decision-4b: se han eliminado ocho bloques del decodificador, el vision tower y la cabeza de lenguaje completa, de modo que el modelo resultante no genera tokens de texto libre sino que calcula unicamente la consulta de decision final en el ultimo bloque. El paquete incorpora la libreria Torchcast para el renderizado y la atencion, y depende de flash-linear-attention y causal-conv1d, lo que sugiere componentes de atencion lineal y convolucion causal en el mecanismo de procesamiento.

El entrenamiento declarado consiste en la fusion de dos adaptadores ya entrenados en BF16, seguida de una inversion del menu de eleccion y un ajuste de calibracion de confianza. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el proceso de "Decision Forge" mas alla de la enumeracion de operaciones citada.

## Capacidades

- Prediccion de elecciones: el modelo emite una eleccion entre un menu invertido, con un valor de confianza asociado.
- Calibracion de confianza: las predicciones por debajo de 0,7 de confianza se combinan con una segunda vista del mismo modelo en orden de longitud.
- Procesamiento de texto unicamente: el vision tower fue eliminado, por lo que no hay capacidades multimodales.
- Entrada por lotes JSONL: consume objetos con `id`, `state` y `question` a traves de `standalone.py`.
- Integracion con JevBench: exporta las clases `Forge` y `ForgeAdapter` para su uso en dicho banco de pruebas.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso segun la informacion disponible.
- Sin modo thinking ni capacidades de audio.
- Soporte multilingue: no disponible.

## Casos de uso

- Evaluacion de modelos de decision: el modelo puede emplearse como referencia en JevBench importando `Forge` y `ForgeAdapter`, ya que el autor proporciona explicitamente esa ruta de integracion.
- Investigacion sobre calibracion de confianza: al incluir un mecanismo de ajuste de calibracion y una regla de combinacion por debajo de 0,7, sirve para estudiar como se comporta la confianza en decisiones binarias o de menu.
- Experimentos de destilacion estructural: la eliminacion de ocho bloques y de la cabeza de lenguaje permite analizar el impacto de recortar profundidad en un modelo de decision.
- Verificacion de reproducibilidad: el paquete incluye SHA256SUMS y un script autonomo, lo que facilita comprobar la integridad de los pesos en entornos de investigacion.
- Pruebas de infraestructura CUDA/Triton: al requerir Triton y una GPU CUDA compatible, puede usarse como caso de prueba para validar pipelines de inferencia con flash-linear-attention y causal-conv1d.
- Analisis de derivados de modelos abiertos: sirve como ejemplo de buenas practicas de trazabilidad (commit del modelo base, LICENSE y NOTICE, aviso de no endorsement) para estudiar licencias y atribucion en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU CUDA compatible obligatoria; el modelo requiere Triton.
- VRAM estimada: no disponible. Con 3,31 mil millones de parametros en BF16, el peso de los pesos ronda los 6,6 GB, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada; la dependencia de Triton y CUDA sugiere que podria ejecutarse en GPUs consumer modernas, pero es una inferencia no verificada.
- Opciones de despliegue: script `standalone.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Entorno declarado: Python 3.12, PyTorch 2.5.1 con CUDA 12.1, Transformers 5.18, accelerate 1.15, safetensors, flash-linear-attention y causal-conv1d.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision derivados de torchcast-decision-4b) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Solo admite peticiones de texto individuales; no hay soporte por lotes ni conversaciones multi-turno.
- No es un generador de texto: la cabeza de lenguaje fue eliminada, por lo que no puede producir respuestas en lenguaje natural.
- Sin vision: el vision tower fue retirado.
- Licencia no declarada en la ficha de Hugging Face; la model card remite a LICENSE y NOTICE del modelo base, que deben revisarse antes de cualquier uso comercial.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Dependencia de un stack fragil y especifico (Transformers 5.18, PyTorch 2.5.1, CUDA 12.1, Triton), lo que complica la reproducibilidad a medio plazo.
- El autor declara explicitamente que no se implica endorsement por parte del modelo base.
- La regla de combinacion de predicciones por debajo de 0,7 de confianza puede alterar el comportamiento esperado y debe validarse en el dominio de aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devabuilds/forge-3.31B-fast
- Modelo base: https://huggingface.co/torchcast-ai/torchcast-decision-4b
- Revision del modelo base: 492bfb19662f3c6e601cc9c4bd2911ac95609ed4
- Repositorio de la libreria Torchcast: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
