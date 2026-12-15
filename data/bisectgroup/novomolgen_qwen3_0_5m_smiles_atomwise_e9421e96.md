# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_e9421e96

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. El checkpoint publicado corresponde a una variante de aproximadamente 473.024 parametros (etiquetada como 0_5m) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Para este checkpoint, con `d_model = 64`, la escala de lectura de logits es `logit_mult = 384 / 64 = 6`, lo que obliga a aplicar un multiplicador sobre los logits antes del muestreo. Es relevante ahora porque forma parte de una familia de modelos quimicos de codigo abierto orientados a generacion molecular atomwise, un nicho donde la mayoria de alternativas son modelos propietarios o de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only) con parametrizacion muP |
| Parametros totales | 473.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only, adaptada al dominio de generacion molecular mediante tokenizacion atomwise sobre cadenas SMILES. El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite reutilizar hiperparametros optimos a traves de distintos anchos de modelo y escalar el readout de logits de forma proporcional (`logits = raw_logits * (384.0 / d_model)`).

Para este checkpoint concreto, `d_model = 64`, de modo que el multiplicador de readout es 6. El autor advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits sera incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado muP automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES de moleculas.
- Generacion molecular atomwise, es decir, construccion de moleculas token a token a nivel de atomo.
- Modelo de lenguaje causal base (pipeline `text-generation`), apto para completar o extender secuencias SMILES.
- Compatible con `text-generation-inference` y endpoints compatibles segun los tags del Hub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues no disponibles (el dominio es notacion quimica, no lenguaje natural).

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, dado que su entrenamiento es especificamente atomwise sobre notacion quimica.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas que amplien un dataset quimico pequeno antes de entrenar modelos de QSAR o de prediccion de actividad.
- Exploracion de espacio quimico en pipelines de optimizacion: usar el modelo como generador dentro de bucles de optimizacion guiada (por ejemplo, filtrado posterior por docking o por reglas de Lipinski).
- Prototipado rapido de modelos quimicos pequenos: con 473.024 parametros, es viable entrenar y evaluar variantes en una unica GPU consumer para experimentacion academica.
- Fine-tuning especifico de familia quimica: partir del checkpoint preentrenado y ajustar con un corpus reducido de SMILES de una clase concreta (por ejemplo, scaffolds o farmacoforos) para generar analogos.
- Integracion en servicios de generacion via TGI: al ser compatible con text-generation-inference y endpoints, puede desplegarse como servicio HTTP para generar moleculas bajo demanda desde una aplicacion de quimioinformatica.
- Validacion de pipelines de tokenizacion atomwise: servir como referencia para comprobar que la carga con `load_novomolgen` y el escalado muP se aplican correctamente antes de escalar a checkpoints mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 473.024 parametros, mas el overhead del runtime de transformers; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con `load_novomolgen` (metodo recomendado por el autor para aplicar el escalado muP), text-generation-inference y endpoints compatibles segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: muestrear con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 6` para `d_model = 64`) produce logits con temperatura efectiva incorrecta. Es obligatorio cargar via `load_novomolgen`.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre SMILES el modelo hereda los sesgos del corpus quimico utilizado, no documentado.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con RDKit u otra herramienta de quimioinformatica.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar el manejo de moleculas grandes o secuencias SMILES extensas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Caveat de produccion: el checkpoint tiene 0 descargas y 0 likes en el momento de la ficha, y el repositorio ocupa 0.0 GB, lo que sugiere un estado muy inicial; conviene validar su comportamiento antes de integrarlo en pipelines productivos.
- Idiomas soportados no disponibles: el modelo no esta orientado a lenguaje natural, por lo que no debe emplearse como modelo conversacional general.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_atomwise_e9421e96
