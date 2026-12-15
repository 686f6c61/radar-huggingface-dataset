# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_e1030e35

## Resumen

NovoMolGen_qwen3_0_5m_smiles_atomwise_e1030e35 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup y construido sobre la arquitectura Qwen3. Su proposito es la generacion de moleculas representadas como cadenas SMILES, un caso de uso de modelado generativo en quimica computacional y descubrimiento de farmacos.

El modelo es extremadamente pequeno: los metadatos del Hub indican 473.024 parametros totales, con una anchura de modelo (d_model) de 64. Se ha entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base d_base = 384, lo que obliga a aplicar un multiplicador de lectura de logits de 384/64 = 6 para muestrear correctamente. Esta es una advertencia critica: no debe usarse con AutoModelForCausalLM sin instalar el hook de escalado muP.

Su relevancia es principalmente metodologica: demuestra el uso de muP para escalar modelos quimicos pequenos y sirve como base para experimentos de generacion molecular y transferencia a configuraciones mayores. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion compacta (d_model = 64), orientada a generacion de texto autoregresiva sobre cadenas SMILES. Se ha entrenado con parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros entre distintos tamanos de modelo. El checkpoint se identifica como "smiles_atomwise", lo que sugiere una tokenizacion o representacion atomo a atomo de las moleculas.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. La model card unicamente documenta el escalado de lectura muP y el procedimiento de carga mediante load_novomolgen.

## Capacidades

- Generacion de moleculas en formato SMILES (dominio quimico).
- Generacion de texto autoregresiva mediante transformers.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en cribado virtual: el modelo puede muestrear cadenas SMILES validas como punto de partida para pipelines de descubrimiento de farmacos, filtrando posteriormente por propiedades fisicoquimicas.
- Aumento de datos quimicos: generar variantes de moleculas para ampliar datasets de entrenamiento de modelos de prediccion de propiedades.
- Experimentos de investigacion sobre muP: servir como checkpoint de referencia para validar tecnicas de escalado de hiperparametros en modelos de lenguaje especializados.
- Prototipado de modelos quimicos ligeros: su tamano reducido permite entrenamiento e inferencia en entornos con recursos muy limitados, ideal para pruebas de concepto.
- Integracion en pipelines de text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como servicio de generacion molecular en prototipos.
- Base para fine-tuning en tareas quimicas especificas: al ser un checkpoint preentrenado, puede ajustarse a conjuntos de datos concretos de moleculas o reacciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32, dado el reducido numero de parametros (473.024); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en consumer GPU: si, en todas las GPU consumer actuales y en CPU.
- Opciones de despliegue: transformers con load_novomolgen (obligatorio para el escalado muP), text-generation-inference y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos comparables de generacion molecular (por ejemplo, ChemGPT, MolGPT o modelos SMILES basados en transformers). Los parametros, contexto, rendimiento y disponibilidad de alternativas no estan documentados en la fuente.

## Limitaciones y advertencias

- Critico: no muestrear directamente con AutoModelForCausalLM sin aplicar el multiplicador muP (logit_mult = 384 / 64 = 6); de lo contrario la temperatura efectiva sera incorrecta. Cargar siempre mediante load_novomolgen.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo generativo de SMILES, puede producir cadenas quimicamente invalidas; requiere validacion posterior.
- Limitaciones de contexto o idioma: no documentadas; el dominio es quimico y no multilingue general.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: modelo de 473.024 parametros orientado a investigacion; no hay benchmarks ni datos de robustez publicados.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_e1030e35
- Repositorio de codigo (load_novomolgen, src.utils.runtime): no disponible como URL en la informacion proporcionada.
