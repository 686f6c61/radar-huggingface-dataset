# AnonyRepo/decision-adapters

## Resumen

decision-adapters es un repositorio de adaptadores LoRA (PEFT) publicados por el usuario AnonyRepo sobre el modelo base Qwen/Qwen3.5-4B-Base. No se trata de un modelo independiente, sino de un conjunto de adaptadores y una cabeza de seleccion ("pointer head") entrenados para una tarea concreta: un modelo de decision que elige la siguiente accion a partir de una lista de candidatas proporcionada por un harness externo. El autor indica explicitamente que no es un navegador autonomo ni un agente completo.

El repositorio contiene varias variantes entrenadas con distintas semillas: el modelo de decision principal (3 semillas), una linea base entrenada con datos publicos (2 semillas) y una ablacion sin la correccion "nofix" (2 semillas). Cada subdirectorio incluye el adaptador en safetensors, la cabeza en PyTorch, la configuracion de PEFT, metricas de desarrollo y los hiperparametros de entrenamiento.

Su relevancia es limitada y de caracter experimental: se publica de forma anonima, sin descargas ni valoraciones, con licencia no comercial y sin resultados de benchmarks en la informacion disponible. Resulta util unicamente como referencia reproducible de un experimento de investigacion sobre seleccion de acciones con adaptadores de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B-Base; incluye pointer head adicional |
| Parametros totales | No disponible (adaptadores LoRA r=16, alpha=32; el modelo base no se redistribuye) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | CC BY-NC 4.0 (el modelo base mantiene su propia licencia) |
| Formato de pesos | safetensors (adaptador) y head.pt (cabeza en PyTorch); repositorio de 0,9 GB |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 y alpha 32 aplicados sobre Qwen/Qwen3.5-4B-Base, un transformer de 4.000 millones de parametros aproximados segun la nomenclatura del modelo base. Ademas del adaptador, cada variante incorpora una "pointer head" almacenada en head.pt que puntua las acciones candidatas suministradas por el harness, de modo que el modelo no genera texto libre sino que selecciona una opcion de una lista cerrada.

El repositorio agrupa tres familias de experimentos con multiples semillas: decision-4b-seed{0,1,2} (modelo de decision), baseline-seed{0,1} (linea base entrenada con datos publicos) y ablation-nofix-seed{0,1} (ablacion). Cada subdirectorio incluye metrics.json con metricas de desarrollo y training_config.json con hiperparametros y recuentos de registros. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Seleccion de la siguiente accion a partir de una lista de candidatas proporcionada por un harness externo.
- Puntuacion de acciones mediante una pointer head entrenada de forma conjunta con el adaptador LoRA.
- Ejecucion en modo de evaluacion reproducible con multiples semillas (3 para el modelo principal, 2 para linea base y ablacion).
- No es un agente autonomo ni un navegador: requiere un harness que genere las candidatas y ejecute la accion elegida.
- Generacion de texto libre, razonamiento general, codigo, matematicas, vision, tool calling, capacidades multilingues y modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible en seleccion de acciones: el repositorio permite comparar el modelo de decision con la linea base y la ablacion bajo las mismas condiciones, gracias a las metricas de desarrollo y los hiperparametros incluidos en cada subdirectorio.
- Evaluacion de adaptadores LoRA de bajo rango: sirve como ejemplo practico de aplicacion de PEFT (r=16, alpha=32) sobre un modelo base de 4B para una tarea de clasificacion sobre candidatas.
- Estudio de ablaciones: la variante ablation-nofix permite medir el impacto de eliminar una correccion concreta del pipeline de entrenamiento frente al modelo principal.
- Analisis de sensibilidad a semillas: las tres semillas del modelo principal y las dos de cada variante permiten estimar la varianza del entrenamiento en tareas de decision.
- Integracion en harness de agentes experimentales: el adaptador puede cargarse con la libreria peft y conectarse a un harness que suministre la lista de acciones candidatas y ejecute la seleccionada.
- Referencia para diseno de cabezas de seleccion: la pointer head en head.pt ilustra como combinar un adaptador LoRA con una cabeza de puntuacion sobre un espacio discreto de acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye archivos metrics.json con metricas de desarrollo por semilla, pero sus valores no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen/Qwen3.5-4B-Base de 4B parametros requiere aproximadamente 8 GB en precision fp16 y alrededor de 4-5 GB en cuantizacion de 4 bits, sin contar la sobrecarga del adaptador LoRA (r=16), que es marginal.
- GPU recomendadas: no disponibles; por tamano del modelo base, cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPU de datacenter (A100, H100) sin problema.
- Compatibilidad con GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas en fp16 o 6 GB o mas con cuantizacion, aunque el autor no lo confirma.
- Opciones de despliegue: la libreria indicada es peft; no se mencionan vLLM, llama.cpp, Ollama ni TGI. La cabeza pointer head.pt requiere carga en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para seleccion de acciones sobre un modelo base de 4B). Como referencia estructural, el propio modelo base Qwen/Qwen3.5-4B-Base seria el punto de partida, pero no se dispone de datos de rendimiento para establecer comparacion.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial del adaptador. El modelo base se rige por su propia licencia, que debe consultarse por separado.
- El modelo no es autonomo: depende de un harness externo que proporcione la lista de acciones candidatas y ejecute la accion seleccionada.
- Publicacion anonima (AnonyRepo), sin descargas ni valoraciones, y con codigo alojado en un repositorio anonimo (anonymous.4open.science): la trazabilidad y el mantenimiento no estan garantizados.
- El modelo base no se redistribuye en este repositorio; es necesario descargarlo desde su propia pagina y verificar compatibilidad de version.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- No se publican resultados de benchmarks ni metricas de desarrollo en la model card, solo archivos metrics.json por semilla cuyo contenido no se detalla.
- El repositorio ocupa 0,9 GB e incluye multiples semillas y variantes; debe seleccionarse el subdirectorio adecuado antes de cargar el adaptador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnonyRepo/decision-adapters
- Codigo (repositorio anonimo): https://anonymous.4open.science/r/decision8184/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
