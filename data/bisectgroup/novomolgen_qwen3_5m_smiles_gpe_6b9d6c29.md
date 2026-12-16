# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_6b9d6c29

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico preentrenados por bisectgroup, orientados a la generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_qwen3_5m_smiles_gpe_6b9d6c29`, emplea la arquitectura Qwen3 con aproximadamente 4,9 millones de parametros y esta especializado en generacion de texto de dominio quimico.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre distintos tamanos de la familia sin reajustar la tasa de aprendizaje. Este checkpoint tiene `d_model = 192`, por lo que requiere aplicar un multiplicador de lectura (`logit_mult = 384 / 192 = 2`) sobre los logits antes de muestrear.

Su relevancia radica en que ofrece un modelo pequeno y ligero (repo de 0,3 GB) para tareas de generacion molecular, util como componente base en pipelines de descubrimiento de farmacos o como punto de partida para fine-tuning en quimica computacional. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 4.922.304 (~4,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 (transformer decoder-only) con parametrizacion de actualizacion maxima (muP), una tecnica que permite transferir hiperparametros optimos entre modelos de distinta anchura. La anchura base de entrenamiento es `d_base = 384`; en este checkpoint `d_model = 192`, por lo que la lectura de logits debe escalarse con `logit_mult = 384 / 192 = 2`.

El entrenamiento se ha realizado sobre datos de cadenas SMILES (representacion textual de moleculas) en el marco del proyecto NovoMolGen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint sugiere un entrenamiento de tipo "gpe" sobre SMILES, pero no hay mas detalles en la model card.

## Capacidades

- Generacion de texto especializada en cadenas SMILES (representacion de moleculas).
- Generacion de moleculas validas para tareas de diseno molecular.
- Modelo base preentrenado, adecuado para fine-tuning en tareas quimicas especificas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio tecnico SMILES).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas que luego se filtran por propiedades fisicoquimicas (Lipinski, QED) antes de simulacion o sintesis.
- Fine-tuning para quimica medicinal: al ser un modelo base pequeno (4,9 M parametros), puede ajustarse con datasets propietarios de moleculas bioactivas sin requerir grandes recursos de computo.
- Aumento de datos (data augmentation) en quimica computacional: generar variantes estructurales de moleculas existentes para entrenar modelos predictivos de propiedades.
- Prototipado rapido de modelos generativos quimicos en entornos con recursos limitados: su tamano reducido permite experimentar en GPUs consumer o incluso CPU.
- Integracion en pipelines de generacion condicionada: combinado con modelos de scoring (docking, ADMET) para busqueda guiada de moleculas.
- Educacion e investigacion en modelado de lenguaje aplicado a quimica: sirve como ejemplo reproducible de muP aplicado a dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,9 M parametros en FP32 ~20 MB de pesos, mas overhead de activaciones y contexto). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (via `load_novomolgen` con el hook de escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte GGUF/llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo base de ~5 M parametros en la familia Qwen3 especializado en SMILES, por lo que su comparativa natural serian otros modelos generativos quimicos de tamano similar (p. ej. variantes de NovoMolGen de mayor anchura), pero no hay metricas publicadas para establecer comparacion cuantitativa.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura (`logit_mult = 384 / d_model = 2` en este checkpoint); de lo contrario la temperatura efectiva de los logits sera incorrecta. Es imprescindible cargar mediante `load_novomolgen`.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con RDKit u otras herramientas.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un dataset quimico concreto puede sobrerrepresentar ciertos espacios quimicos.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el dominio es exclusivamente SMILES.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; revisar obligaciones de la licencia.
- Caveat para produccion: modelo base preentrenado, no ajustado para instrucciones ni para seguridad; requiere fine-tuning y validacion antes de uso productivo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_6b9d6c29
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
