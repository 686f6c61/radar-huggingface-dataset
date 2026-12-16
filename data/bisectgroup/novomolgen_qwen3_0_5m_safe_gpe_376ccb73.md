# bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_376ccb73

## Resumen

NovoMolGen_qwen3_0_5m_safe_gpe_376ccb73 es un checkpoint de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. El modelo esta orientado a la generacion de moleculas y se distribuye como un checkpoint preentrenado con licencia Apache 2.0, lo que permite uso comercial y modificacion sin restricciones significativas.

El checkpoint tiene un tamano muy reducido: 528.512 parametros totales, con un ancho de modelo (`d_model`) de 64. Se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con ancho base `d_base = 384`, lo que implica que la lectura de logits requiere un multiplicador especifico (`logit_mult = 384 / 64 = 6`). Este detalle es critico para la inferencia correcta: cargar el modelo directamente con `AutoModelForCausalLM` sin aplicar el escalado muP produce temperaturas efectivas incorrectas.

Su relevancia radica en que ejemplifica el uso de modelos de lenguaje ultracompactos y especializados en dominios cientificos (quimica) bajo tecnicas de escalado de parametrizacion (muP), que permiten transferir hiperparametros entre anchos de modelo y facilitar el escalado controlado de checkpoints pequenos a mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), con parametrizacion muP |
| Parametros totales | 528.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only, pero con un ancho de capa muy reducido (`d_model = 64`). El entrenamiento se realiza bajo maximal-update parameterization (muP) con ancho base `d_base = 384`, una tecnica que permite que los hiperparametros optimos (tasa de aprendizaje, inicializacion, etc.) se transfieran de forma consistente entre modelos de distinto tamano. En este checkpoint, la salida de logits debe escalarse por `384 / 64 = 6` para obtener la temperatura efectiva correcta durante el muestreo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `safe_gpe` y el identificador `376ccb73` sugieren una variante especifica dentro de una familia de checkpoints, pero no se detalla su significado en la informacion proporcionada.

## Capacidades

- Generacion de texto especializada en quimica y generacion de moleculas.
- Modelado de lenguaje quimico (representaciones tipo SMILES o similares, segun la naturaleza de NovoMolGen).
- Compatible con la libreria `transformers` y con text-generation-inference.
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo agente: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear estructuras quimicas validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en lenguaje quimico.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo compacto (528k parametros), puede ejecutarse en CPU o GPU de gama baja para generar grandes volumenes de candidatos en pipelines de alto rendimiento.
- Prototipado rapido de modelos quimicos en investigacion: su tamano minimo permite experimentar con tecnicas muP y comparar checkpoints de distintos anchos sin requerir infraestructura pesada.
- Integracion en pipelines de CI/CD para validacion de modelos: al cargarse via `transformers` y ser compatible con endpoints, puede desplegarse en servicios de inferencia ligeros para pruebas automatizadas.
- Educacion y demostraciones de muP: el checkpoint sirve como ejemplo practico de como aplicar el multiplicador de lectura `logit_mult = 384 / d_model` en modelos de distinto ancho.
- Generacion de datos sinteticos para aumento de datasets quimicos: puede producir moleculas adicionales para entrenar o validar otros modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (528k parametros), y aun menor en cuantizacion de 8 o 4 bits.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers`, text-generation-inference (TGI), endpoints compatibles; no se confirma soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. No obstante, por categoria (modelos de lenguaje quimico de muy bajo parametraje), podria compararse con otros checkpoints de la familia NovoMolGen de distinto ancho (`d_model`), pero no se aportan datos concretos de rendimiento ni de disponibilidad de esos checkpoints.

## Limitaciones y advertencias

- El uso directo con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / 64 = 6`) produce logits con temperatura efectiva incorrecta; es obligatorio cargar via `load_novomolgen`.
- El tamano extremadamente reducido (528k parametros) limita la calidad y coherencia de las generaciones frente a modelos de mayor escala.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la validez quimica de las moleculas generadas antes de cualquier aplicacion real.
- No se especifica la longitud de contexto soportada, lo que impide planificar tareas que requieran ventanas largas.
- El checkpoint tiene 0 descargas y 0 likes en el Hub, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_safe_gpe_376ccb73
