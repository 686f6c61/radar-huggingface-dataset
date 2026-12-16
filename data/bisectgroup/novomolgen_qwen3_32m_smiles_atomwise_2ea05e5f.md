# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_2ea05e5f

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_2ea05e5f es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES con tokenizacion atomwise. Con 31.928.064 parametros totales, es un modelo compacto disenado para tareas de generacion molecular y modelado de espacio quimico, no para proposito general.

El checkpoint se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. Para esta configuracion concreta (`d_model = 384`), el multiplicador de readout muP es `logit_mult = 384 / 384 = 1`, por lo que no requiere escalado adicional en inferencia. Sin embargo, la model card advierte de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, y recomienda cargar siempre mediante la utilidad `load_novomolgen`.

Su relevancia radica en que ofrece un modelo de dominio especifico (quimica computacional) con licencia Apache 2.0, pesos en safetensors y compatibilidad con el ecosistema transformers y text-generation-inference, lo que facilita su integracion en pipelines de descubrimiento de farmacos y diseno molecular generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen3 |
| Parametros totales | 31.928.064 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de dominio quimico, no multilingue general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization), d_base = 384 |
| Multiplicador de readout muP | 1 (384 / 384) |
| Tokenizacion | Atomwise sobre cadenas SMILES |
| Libreria | transformers |
| Tamano del repositorio | 1.7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar, configurado con una anchura de 384 dimensiones y 31,9 millones de parametros. La tokenizacion es atomwise sobre representaciones SMILES, lo que significa que los atomos y sus enlaces se tokenizan de forma granular para facilitar el aprendizaje de la sintaxis quimica y la validez de las moleculas generadas.

El entrenamiento se realiza bajo parametrizacion de actualizacion maxima (muP), una tecnica que permite transferir hiperparametros optimos entre anchuras de modelo y estabiliza el entrenamiento a distintas escalas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La unica consideracion tecnica critica documentada es la necesidad de aplicar el multiplicador de readout muP (`logit_mult = 384 / d_model`) al muestrear, que en este checkpoint vale 1.

## Capacidades

- Generacion de moleculas en formato SMILES mediante modelado autoregresivo.
- Modelado de lenguaje quimico de dominio especifico (chemical language model).
- Generacion de texto tecnico restringida al espacio de representaciones SMILES.
- Compatibilidad con el ecosistema transformers y text-generation-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (modelo de dominio, no generalista).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas para construir librerias virtuales de compuestos que despues se filtran por propiedades ADMET o docking molecular.
- Aumento de datos quimicos: generar variantes de moleculas existentes para ampliar datasets de entrenamiento de modelos predictivos de propiedades, aprovechando la tokenizacion atomwise para preservar la validez sintactica.
- Exploracion de espacio quimico: muestrear moleculas fuera de las bases de datos conocidas (ChEMBL, ZINC) para identificar scaffolds novedosos antes de sintesis.
- Optimizacion guiada de moleculas: usar el modelo como generador base en bucles de optimizacion (por ejemplo, con filtros de penalizacion o scoring externo) para refinar candidatos hacia propiedades objetivo.
- Preentrenamiento base para fine-tuning quimico: servir como checkpoint inicial para ajustar tareas especificas como generacion condicionada a propiedades o edicion molecular.
- Integracion en pipelines de text-generation-inference: desplegar el modelo como endpoint compatible para servir generacion de SMILES en aplicaciones de quimica computacional.
- Prototipado en entornos con recursos limitados: con 31,9 millones de parametros, cabe en GPU de consumo para experimentacion rapida en laboratorios de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo de pesos (31,9 M x 4 bytes), mas overhead de activaciones y contexto; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB de pesos, mas overhead; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference (endpoints compatibles), y potencialmente llama.cpp u Ollama si se convierte a GGUF, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano reducido, se espera baja latencia en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise | 31,9 M | No disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos quimicos comparables (p. ej. ChemGPT, MolGPT) | No disponible | No disponible | Quimica (SMILES) | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La comparativa cualitativa se limita a senalar que NovoMolGen se distingue por su arquitectura Qwen3, tokenizacion atomwise y entrenamiento muP, con licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: aunque el modelo se entrena sobre cadenas SMILES, no hay garantia de que todas las muestras sean quimicamente validas; se recomienda validacion con RDKit u otra libreria quimica.
- Necesidad de aplicar el multiplicador muP: muestrear directamente con `AutoModelForCausalLM` sin el hook de `load_novomolgen` puede producir temperaturas efectivas incorrectas, aunque en este checkpoint concreto `logit_mult = 1`.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que pueden existir sesgos hacia ciertos scaffolds o regiones del espacio quimico.
- Alucinacion: como modelo generativo, puede producir moleculas plausibles pero sin sentido quimico o con propiedades no deseadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar atribuciones y condiciones de la licencia.
- Idiomas y contexto: no hay informacion sobre longitud de contexto ni soporte multilingue; el modelo es de dominio quimico y no debe usarse para tareas generales de lenguaje.
- Caveat para produccion: el modelo no tiene descargas ni likes registrados en el Hub, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_2ea05e5f
- Paper, blog, repositorio o demos adicionales: no disponibles en la informacion proporcionada.
