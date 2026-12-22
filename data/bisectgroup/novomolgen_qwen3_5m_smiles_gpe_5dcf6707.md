# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_5dcf6707

## Resumen

NovoMolGen es un modelo de lenguaje quimico de tipo causal (arquitectura Qwen3) desarrollado por bisectgroup para la generacion de moleculas representadas como cadenas SMILES. Con 4.922.304 parametros totales y un `d_model` de 192, es un checkpoint preentrenado de la familia NovoMolGen orientado a tareas de generacion molecular y quimica computacional, no a proposito general.

El modelo se entrena bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`. Esto implica que la lectura de logits requiere un multiplicador `logit_mult = 384 / d_model = 2`; si se carga directamente con `AutoModelForCausalLM` sin aplicar dicho factor, la temperatura efectiva de muestreo sera incorrecta. El sufijo `gpe` y el identificador `5dcf6707` corresponden a una variante concreta del checkpoint, no documentada en la informacion disponible.

Su relevancia es acotada: es un modelo muy pequeno (5M parametros) pensado como pieza de investigacion o como base para fine-tuning en pipelines de diseno molecular, con licencia Apache 2.0 y formato safetensors compatible con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3) |
| Parametros totales | 4.922.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision no especificada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal, segun la etiqueta `qwen3` de la model card. El tamano de pesos (4,9M parametros) y el `d_model = 192` indican una configuracion muy reducida, adecuada para experimentacion rapida y entrenamiento en hardware modesto.

El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, lo que permite transferir hiperparametros entre anchuras del modelo. El autor advierte explicitamente que la lectura de logits debe escalarse con `logit_mult = 384 / d_model` (igual a 2 en este checkpoint) y recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto especializado en quimica y representaciones SMILES de moleculas.
- Generacion molecular condicionada (segun el prefijo `gpe`, aunque su significado no esta documentado en la informacion disponible).
- Compatible con la libreria transformers y con text-generation-inference.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo opera sobre notacion SMILES, no sobre lenguaje natural).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en notacion quimica.
- Filtrado y enriquecimiento de librerias quimicas: integrado en un pipeline que genera moleculas y las valida con RDKit, el modelo puede ampliar conjuntos de compuestos de forma automatizada.
- Fine-tuning para quimica de una familia concreta: al tener solo 5M parametros, es viable reentrenarlo con un dataset reducido de moleculas de una clase objetivo (por ejemplo, inhibidores de una diana) en una unica GPU.
- Prototipado de modelos generativos en quimica: sirve como banco de pruebas para experimentos de muP, escalado de anchura o estrategias de decodificacion antes de pasar a modelos mayores.
- Generacion de SMILES para aumento de datos: puede producir variantes estructurales de moleculas existentes para entrenar otros modelos predictivos de propiedades.
- Investigacion sobre parametrizacion muP: el checkpoint es un ejemplo funcional de transferencia de hiperparametros entre anchuras, util para validar implementaciones de muP en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,9M parametros x 4 bytes), por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (obligatorio para el escalado muP), text-generation-inference (segun los tags), y endpoints compatibles. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, modelos de generacion molecular basados en transformers como ChemGPT o MolT5 operan en rangos de parametros superiores (decenas a cientos de millones), pero no se dispone de datos verificados para establecer una comparativa numerica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe | 4,9M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Carga incorrecta: usar `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2`) produce logits con temperatura efectiva erronea; es obligatorio usar `load_novomolgen`.
- Tamano muy reducido (5M parametros): la calidad y diversidad de las moleculas generadas sera limitada en comparacion con modelos de mayor escala.
- Riesgo de generar SMILES invalidos o moleculas quimicamente inestables; se recomienda validacion posterior con herramientas como RDKit.
- No se documentan sesgos, idiomas soportados ni composicion del dataset de entrenamiento.
- El significado del sufijo `gpe` y del identificador `5dcf6707` no esta documentado, lo que dificulta reproducir exactamente la variante.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero no se detallan restricciones adicionales del autor.
- Solo 2 descargas y 0 likes en el Hub: modelo practicamente sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_5dcf6707
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
