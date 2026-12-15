# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_52629635

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado para la generacion de moleculas en representacion SMILES, desarrollado por bisectgroup. Se trata de un checkpoint de la familia NovoMolGen con backbone Qwen3 de aproximadamente 4,76 millones de parametros (etiquetado como "5m" en el nombre), entrenado especificamente sobre datos quimicos con un esquema de representacion atomwise.

El modelo resuelve la tarea de generacion de moleculas validas como texto mediante un modelo causal de lenguaje, lo que permite integrarlo en pipelines de descubrimiento de farmacos y diseno molecular generativo. Su relevancia tecnica reside en que se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de readout (`logit_mult = 384 / d_model = 2` para este checkpoint de `d_model = 192`) para obtener temperaturas de muestreo correctas.

Es un modelo muy pequeno (repo de 0,3 GB), de licencia Apache 2.0, publicado en diciembre de 2026 y con cero descargas en el momento de la consulta, lo que indica que es un checkpoint de investigacion reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (backbone Qwen3) con parametrizacion muP |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3, adaptada al dominio quimico mediante representacion atomwise de moleculas en formato SMILES. El checkpoint tiene `d_model = 192` y fue entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de optimizacion entre anchuras de modelo distintas.

La innovacion tecnica destacable es el escalado de readout de muP: los logits deben multiplicarse por `384 / d_model` (en este caso, factor 2) antes del muestreo. La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar este multiplicador, ya que la temperatura efectiva seria incorrecta. Se recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado de readout. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante decodificacion autoregresiva.
- Generacion de texto de dominio quimico (no se documenta capacidad general de lenguaje).
- Modelado causal de secuencias quimicas con representacion atomwise.
- Compatible con la libreria `transformers` y con text-generation-inference (endpoints compatibles).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el modelo esta especializado en notacion quimica.

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo puede muestrear SMILES validos como punto de partida para cribado virtual, aplicando el multiplicador muP para controlar la temperatura de muestreo.
- Filtrado y priorizacion de espacios quimicos: integrado en pipelines que generan moleculas y las evaluan con predictores de propiedades (ADME, toxicidad) para reducir el espacio de busqueda.
- Aumento de datos en quimioinformatica: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Diseno molecular guiado por prompt: condicionar la generacion mediante prefijos o prompts quimicos para explorar familias de compuestos relacionadas.
- Prototipado de modelos generativos quimicos en investigacion: su tamano reducido (4,76 M de parametros) permite experimentar con muP, representaciones atomwise y estrategias de muestreo en entornos academicos con recursos limitados.
- Integracion en servicios de inferencia ligeros: al ser un modelo pequeno y compatible con text-generation-inference, puede desplegarse en endpoints de bajo coste para tareas de generacion molecular en produccion experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,76 M de parametros, repo de 0,3 GB); muy inferior con cuantizacion, aunque no se documentan formatos cuantizados.
- GPU recomendadas: cualquier GPU moderna, incluidas consumer; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con la funcion `load_novomolgen` del repositorio de codigo del autor; text-generation-inference (endpoints compatibles); no se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_atomwise_52629635 | 4,76 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de generacion molecular en SMILES | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Riesgo de generar SMILES quimicamente invalidos; no se documenta tasa de validez.
- Requiere aplicar obligatoriamente el multiplicador muP de readout (`logit_mult = 2` para `d_model = 192`); cargar con `AutoModelForCausalLM` sin el hook produce temperaturas efectivas incorrectas.
- No se documenta la longitud de contexto, lo que limita el diseno de prompts largos.
- Modelo de dominio especifico (quimica); no es adecuado para tareas generales de lenguaje.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo se distribuye sin garantias.
- Cero descargas y publicacion muy reciente: no hay evidencia de comunidad ni validacion externa.
- No se documentan cuantizaciones ni soporte de motores de inferencia alternativos (llama.cpp, vLLM).

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_52629635
