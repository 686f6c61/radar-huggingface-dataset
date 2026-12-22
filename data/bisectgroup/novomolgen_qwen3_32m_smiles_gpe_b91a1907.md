# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_b91a1907

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_b91a1907 es un punto de control preentrenado de un modelo de lenguaje quimico (chemical language model) de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un transformer de tipo Qwen3 con 32,26 millones de parametros totales y una anchura de modelo (`d_model`) de 384, entrenado para generacion de moleculas en representacion SMILES (lineas de texto que codifican estructuras quimicas).

El modelo resuelve la tarea de generacion de moleculas validas mediante generacion de texto autoregresiva: dado un prefijo o una condicion inicial, produce cadenas SMILES que representan compuestos quimicos. Es relevante porque aplica parametrizacion muP (maximal-update parameterization) con una anchura base de 384, lo que permite escalar la anchura del modelo sin reajustar hiperparametros de forma manual, y porque su licencia Apache 2.0 facilita su uso comercial e investigador.

El checkpoint esta pensado para ser cargado mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado de readout de muP (`logit_mult = 384 / d_model`). En este checkpoint concreto `d_model = 384`, por lo que el multiplicador es 1, pero la carga directa con `AutoModelForCausalLM` sin ese hook puede producir temperaturas efectivas incorrectas en anchuras distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, adaptada al dominio quimico. La anchura del modelo es `d_model = 384` y el total de parametros es de 32,26 millones. El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que las logits se escalan como `logits = raw_logits * (384.0 / d_model)`. Para este checkpoint, al coincidir `d_model` con la anchura base, el factor de escalado es 1.

El nombre del checkpoint (`smiles_gpe_b91a1907`) indica que el entrenamiento se ha realizado sobre representaciones SMILES, presumiblemente con algun esquema de preentrenamiento tipo GPE (no se detalla en la informacion disponible). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de muP para permitir el escalado de anchura del modelo de forma consistente.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES que representan moleculas.
- Generacion de moleculas condicionada por prefijo (generacion autoregresiva a partir de un prompt SMILES parcial).
- Modelado de lenguaje causal sobre secuencias SMILES.
- Compatible con `text-generation-inference` y con endpoints compatibles segun los tags del repositorio.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio o modo de pensamiento (thinking mode) en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES a partir de un prefijo o condicion inicial, sirviendo como generador de propuestas para cribado virtual posterior.
- Aumento de datos quimicos: generar moleculas sinteticas validas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad, solubilidad).
- Optimizacion de leads: dado un SMILES de partida como prefijo, generar variantes estructurales que exploren el espacio quimico cercano.
- Filtrado y priorizacion en pipelines de quimica computacional: integrar el modelo como generador en un pipeline que valide las moleculas generadas con RDKit y las puntue con modelos de docking o propiedades.
- Investigacion en modelado de lenguaje de dominio cientifico: servir como checkpoint base para experimentos de escalado bajo muP y comparacion de arquitecturas Qwen3 en dominios especializados.
- Prototipado rapido de generadores quimicos: al ser un modelo de 32M de parametros y licencia Apache 2.0, es adecuado para pruebas academicas y prototipos en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,26 millones de parametros en precision FP32 (aproximadamente 129 MB de pesos), en FP16/BF16 aproximadamente 65 MB, y en cuantizacion de 8 bits alrededor de 32 MB. El tamano del repositorio es de 1,9 GB, lo que sugiere que puede incluir otros artefactos ademas de los pesos.
- GPU recomendadas: el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: `transformers` (con la utilidad `load_novomolgen` para aplicar el escalado muP), `text-generation-inference` (segun los tags), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia general de la misma categoria (modelos de lenguaje quimico basados en transformers para generacion de SMILES), existirian alternativas como ChemGPT o MolGPT, pero no se dispone de datos verificados de parametros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- El modelo debe cargarse mediante `load_novomolgen` para aplicar correctamente el escalado de readout de muP; la carga directa con `AutoModelForCausalLM` sin el hook puede producir temperaturas efectivas incorrectas en anchuras distintas de 384.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion (generacion de SMILES invalidos o quimicamente inverosimiles), ni limitaciones de contexto o idioma.
- No se especifica la longitud de contexto soportada, lo que limita el diseno de prompts largos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos completos.
- Al ser un checkpoint preentrenado (no afinado para una tarea concreta), su rendimiento en tareas especificas de generacion condicionada puede requerir ajuste fino adicional.
- El numero de descargas (12) y likes (0) es muy bajo, lo que sugiere un modelo poco validado por la comunidad; conviene realizar evaluaciones propias antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_b91a1907
