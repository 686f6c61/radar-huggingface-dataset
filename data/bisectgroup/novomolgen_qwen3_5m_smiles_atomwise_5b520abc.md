# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5b520abc

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de tipo causal LM, construido sobre una arquitectura Qwen3, especializado en la generacion de moleculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se distribuye bajo licencia Apache 2.0 en Hugging Face. El checkpoint concreto tiene 4.755.840 parametros y una anchura de modelo (`d_model`) de 192.

El modelo esta entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, por lo que la lectura de logits requiere un multiplicador de escala (`logit_mult = 384 / d_model = 2` en este checkpoint) para que la temperatura efectiva sea correcta. Es un detalle critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar ese factor produce distribuciones mal calibradas.

Su relevancia radica en que ofrece un modelo quimico pequeno, ligero (repo de 0,3 GB) y de codigo abierto para generacion molecular atomwise a partir de SMILES, utilizable en pipelines de descubrimiento de farmacos o diseno de materiales con hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal LM) con parametrizacion muP |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal con atencion estandar, configurado con `d_model = 192`. El entrenamiento se realiza bajo muP (maximal-update parameterization) con anchura base de 384, lo que permite transferir hiperparametros entre anchuras de modelo. La tarea es generacion de texto en el dominio quimico, concretamente generacion molecular atomwise en formato SMILES.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El unico mecanismo destacable documentado es el escalado muP del readout de logits, que debe aplicarse obligatoriamente mediante `load_novomolgen`.

## Capacidades

- Generacion de texto en el dominio quimico, orientada a la produccion de moleculas en notacion SMILES.
- Generacion molecular atomwise (el sufijo `atomwise` del checkpoint indica este modo de generacion).
- Modelo de lenguaje causal autoregresivo estandar de la familia Qwen3.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: no disponibles; el dominio es SMILES y terminologia quimica.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con RDKit para propiedades drug-like (Lipinski, QED), acelerando la generacion de librerias virtuales.
- Diseno de materiales y quimica computacional: generacion de estructuras moleculares candidatas para simulacion posterior (DFT, docking) en pipelines de cribado.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas para ampliar datasets de entrenamiento de modelos QSAR.
- Fine-tuning de dominio especifico: al ser un checkpoint preentrenado pequeno (4,7 M de parametros), sirve como base para ajuste fino en subdominios quimicos concretos con recursos limitados.
- Integracion en entornos de investigacion con hardware modesto: su tamano reducido permite ejecutarlo en CPU o en GPUs consumer para experimentacion rapida.
- Reproduccion de experimentos muP: util como referencia para estudiar el escalado de modelos bajo parametrizacion muP en dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (4,7 M de parametros), y muy por debajo en fp16/bf16; el repo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien ejecutable en CPU.
- Cabe en cualquier GPU consumer y en hardware de gama baja.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook de escalado muP), compatible con text-generation-inference y endpoints compatibles segun los tags del Hub. No se documentan soportes especificos de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia Qwen3 (arquitectura base), pero no se han aportado resultados ni especificaciones de alternativas de generacion molecular para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` (en este checkpoint, factor 2); de lo contrario la temperatura efectiva de la distribucion de logits sera incorrecta.
- Carga recomendada exclusivamente via `load_novomolgen`, que instala el hook de escalado del readout.
- Riesgo de generacion de SMILES invalidos: como modelo generativo de texto, puede producir cadenas SMILES sintacticamente incorrectas que requieren validacion con herramientas quimicas (p. ej. RDKit).
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: inherente a modelos generativos; en quimica se traduce en moleculas plausibles pero no sintetizables o con propiedades no verificadas.
- Limitaciones de idioma y contexto: no documentadas; el dominio efectivo es SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat de produccion: el modelo es un checkpoint preentrenado de investigacion sin datos publicados de rendimiento; no se recomienda su uso en produccion sin evaluacion previa en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_5b520abc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
