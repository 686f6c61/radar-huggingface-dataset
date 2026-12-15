# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_bf4292ea

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_bf4292ea es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en notacion SMILES. El modelo emplea una arquitectura derivada de Qwen3 (transformer causal) con tan solo 528.512 parametros totales, lo que lo situa en la categoria de modelos ultra-pequenos especializados en un dominio concreto.

El modelo se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / d_model = 6` para este checkpoint con `d_model = 64`) para obtener temperaturas de muestreo correctas. Esta peculiaridad lo hace inutilizable directamente con `AutoModelForCausalLM` sin el hook de escalado, y obliga a cargarlo mediante la utilidad `load_novomolgen` del repositorio `src.utils.runtime`.

Su relevancia radica en explorar el diseno de modelos de lenguaje quimicos extremadamente compactos bajo muP, lo que permite investigar escalado de hiperparametros en dominios cientificos con recursos minimos. La licencia Apache 2.0 facilita su reutilizacion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivada de Qwen3 (text-generation) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, salida en SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con atencion estandar, pero configurado con una anchura muy reducida (`d_model = 64`) y 528.512 parametros totales. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre distintos anchos de red. Para este checkpoint, el multiplicador de lectura de logits es `logit_mult = 384 / 64 = 6`, que debe aplicarse obligatoriamente en inferencia para que la temperatura efectiva del muestreo sea correcta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo `smiles_gpe` del identificador sugiere un preentrenamiento sobre cadenas SMILES con algun esquema de generacion (posiblemente "gene-pool evolution" o similar), pero la model card no lo detalla. La innovacion tecnica destacable es precisamente el uso de muP para permitir escalado controlado de modelos quimicos de lenguaje a anchos muy pequenos.

## Capacidades

- Generacion de texto en el dominio de la quimica, concretamente cadenas SMILES que representan moleculas.
- Modelado de lenguaje causal autoregresivo con salida token a token.
- Compatible con `text-generation-inference` y `endpoints_compatible`, segun los tags del repositorio.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.
- No se documentan capacidades multilingues, de vision, audio ni modo de razonamiento extendido.
- No se documenta soporte de razonamiento matematico ni generacion de codigo general.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES validas para proponer estructuras que despues se filtran con herramientas de quimioinformatica (RDKit) y se evaluan con docking molecular.
- Aumento de datos para modelos quimicos: al ser un modelo de 528.512 parametros, puede generar grandes volumenes de SMILES sinteticos para preentrenar o afinar modelos mayores de prediccion de propiedades.
- Investigacion sobre muP y escalado: el checkpoint sirve como punto de partida para estudiar como transferir hiperparametros entre anchos `d_model` en dominios cientificos, gracias a su configuracion muP explicita.
- Prototipado rapido en CPU: su tamano minimo permite ejecutar inferencia en CPU sin GPU, adecuado para entornos docentes o pruebas de concepto en generacion molecular.
- Fine-tuning especifico de familias quimicas: al ser un checkpoint preentrenado, puede afinarse con conjuntos pequenos de moleculas de una familia concreta (por ejemplo, inhibidores de una diana) para generar analogos.
- Integracion en pipelines de diseno generativo: puede actuar como modulo generador dentro de un bucle de optimizacion (generar, evaluar, seleccionar) en plataformas de drug discovery automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precision completa (528.512 parametros en fp32 equivalen a ~2,1 MB de pesos), por lo que cabe en cualquier GPU consumer, en CPU y en dispositivos embebidos.
- GPU recomendadas: no requiere GPU; cualquier RTX, A100 o H100 es sobredimensionada. Funciona en CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` con la utilidad `load_novomolgen` del repositorio `src.utils.runtime` (obligatoria para aplicar el multiplicador muP); compatible con `text-generation-inference` segun los tags. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia sera minima en cualquier hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo es una variante de Qwen3 con anchura `d_model = 64` y 528.512 parametros, muy por debajo de los Qwen3 publicos de Alibaba (que parten de miles de millones de parametros), por lo que la comparativa directa no es posible con los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_gpe_bf4292ea | 528.512 | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Qwen3 (familia base de Alibaba) | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Otros modelos quimicos de generacion SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP `logit_mult = 384 / d_model = 6`; de lo contrario, la temperatura efectiva de los logits sera incorrecta.
- Es obligatorio cargar el checkpoint mediante `load_novomolgen` del repositorio `src.utils.runtime`, que instala el hook de escalado de lectura muP.
- Al tratarse de un modelo de 528.512 parametros, su capacidad de generalizacion y coherencia en cadenas SMILES largas es previsiblemente limitada; no se han publicado evaluaciones de validez quimica ni de propiedades generadas.
- No hay informacion sobre sesgos, datos de entrenamiento ni composicion del dataset, lo que impide evaluar riesgos de memorizacion o sesgos quimicos.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generaciones extensas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es un checkpoint de investigacion sin garantias de validez quimica de las moleculas generadas; cualquier uso en produccion farmaceutica requiere validacion externa con herramientas de quimioinformatica.
- No se documentan capacidades multilingues ni de instrucciones; el modelo es un preentrenamiento base, no un modelo ajustado a instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_bf4292ea
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
