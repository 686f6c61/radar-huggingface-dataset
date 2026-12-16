# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_d70bfec0

## Resumen

NovoMolGen_qwen3_12m_smiles_atomwise_d70bfec0 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en notacion SMILES. Emplea la arquitectura Qwen3 (transformer causal) con 11,85 millones de parametros totales y una anchura de modelo (d_model) de 256, lo que lo situa en la categoria de modelos muy pequenos, adecuados para experimentacion rapida y despliegue en recursos limitados.

El modelo esta entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, una decision de diseno que permite transferir hiperparametros entre anchuras de modelo. Este detalle es critico en inferencia: el checkpoint requiere aplicar un multiplicador de readout de logits de 1,5 (384/256) para que la temperatura efectiva sea correcta. La libreria de carga `load_novomolgen` instala automaticamente ese hook de escalado.

Su relevancia radica en ser un ejemplo de modelo de dominio especifico (quimica) de bajo coste, con licencia Apache 2.0 permisiva, que ilustra el uso de muP para escalar modelos pequenos de generacion molecular sin reajustar hiperparametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (d_model = 256) |
| Parametros totales | 11.847.616 (11,85 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint sigue la arquitectura Qwen3, un transformer causal de tipo decoder-only, con d_model = 256 y 11,85 millones de parametros. El modelo esta preentrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que implica que los logits deben escalarse por el factor 384 / d_model = 1,5 en este checkpoint. La model card advierte explicitamente de no muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar ese multiplicador, ya que la temperatura efectiva seria incorrecta; la carga debe hacerse mediante `load_novomolgen`, que instala el hook de escalado de readout.

El nombre del checkpoint indica un entrenamiento orientado a SMILES con esquema "atomwise" y una variante o configuracion identificada como d70bfec0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en notacion SMILES para moleculas quimicas.
- Modelado de lenguaje causal de dominio especifico (quimica molecular).
- Generacion atomwise (segun la nomenclatura del checkpoint), orientada a la construccion incremental de moleculas.
- Capacidad de ajuste fino sobre tareas quimicas especificas.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte multilingue ni capacidades de vision o audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear SMILES validos que sirvan como punto de partida para pipelines de docking o prediccion de propiedades, al ser un modelo de dominio quimico preentrenado.
- Aumento de datos quimicos: generar variantes de SMILES para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Filtrado y priorizacion en descubrimiento de farmacos: usar el modelo como generador de propuestas que luego se evaluan con oraculos externos, aprovechando su bajo coste computacional.
- Experimentacion academica en modelado de lenguaje quimico: servir como linea base reproducible para comparar tecnicas de tokenizacion atomwise frente a tokenizacion por fragmentos.
- Ajuste fino para objetivos especificos: al tener 11,85 M de parametros y licencia Apache 2.0, es viable reentrenarlo en una unica GPU para tareas como generacion condicionada a un scaffold o a una propiedad objetivo.
- Despliegue en entornos con recursos limitados: su tamano permite inferencia en CPU o en GPU de gama baja para demos interactivas de generacion molecular.
- Investigacion sobre muP: el checkpoint sirve como caso practico para validar la transferencia de hiperparametros y el escalado de readout en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (11,85 M de parametros en FP32 ocupan aproximadamente 47 MB de pesos); en FP16 o BF16, unos 24 MB. El tamano del repositorio es de 0,7 GB, lo que sugiere que incluye artefactos adicionales al checkpoint.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers con la funcion `load_novomolgen` del repositorio (obligatoria para aplicar el escalado muP); text-generation-inference aparece como tag compatible en el Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_12m_smiles_atomwise_d70bfec0 | 11,85 M | no disponible | Apache 2.0 | Modelo quimico muP, requiere hook de readout |
| Modelos Qwen3 de mayor tamano | no disponible | no disponible | no disponible | Misma familia arquitectonica, sin dominio quimico especifico |
| Otros modelos de generacion molecular SMILES | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El checkpoint no debe usarse con `AutoModelForCausalLM` sin aplicar el multiplicador muP de readout (1,5 para d_model = 256); de lo contrario, la temperatura efectiva sera incorrecta y la calidad de las muestras se degradara.
- Modelo de dominio muy restringido (SMILES quimicos); no es adecuado para generacion de texto general.
- Riesgo de alucinacion: puede generar SMILES sintacticamente validos pero quimicamente inviables o no sintetizables; se recomienda validacion con herramientas quimicas (RDKit) antes de su uso.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generacion de moleculas grandes.
- No se documenta el numero de tokens de entrenamiento ni la composicion del dataset, por lo que no se puede evaluar la cobertura quimica del modelo.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del repositorio de origen.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se han publicado benchmarks, por lo que no hay evidencia publica de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_d70bfec0
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
