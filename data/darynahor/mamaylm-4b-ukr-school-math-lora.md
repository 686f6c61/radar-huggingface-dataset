# DarynaHor/MamayLM-4B-ukr-school-math-lora

## Resumen

MamayLM-4B-ukr-school-math-lora es un adaptador LoRA publicado por DarynaHor sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un ajuste del modelo Gemma 3 de 4B parametros orientado a búlgaro y otros idiomas. El nombre del adaptador sugiere un ajuste supervisado (SFT) para matematicas escolares en ucraniano, aunque la model card no documenta explicitamente el dataset, los hiperparametros ni los objetivos de entrenamiento.

El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,2 GB), no el modelo completo. Se trata de un artefacto experimental de bajo perfil: cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con la model card generada a partir de la plantilla por defecto de Hugging Face, con la mayoria de campos marcados como "More Information Needed".

Su relevancia es limitada y muy especifica: sirve como ejemplo de adaptacion de un modelo multilingue pequeno (4B) a un dominio concreto (matematicas escolares en ucraniano) mediante PEFT y Unsloth, pero carece de documentacion suficiente para evaluar su calidad o reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | 4B en el modelo base; el adaptador ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; heredada del modelo base (no documentada aqui) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles; el nombre sugiere ucraniano, el modelo base esta orientado a búlgaro y multilingue |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo basado en la arquitectura Gemma 3 de Google DeepMind con 4B parametros. Gemma 3 emplea un transformer decoder-only con atencion por ventanas deslizantes y atencion global intercaladas, aunque los detalles exactos del modelo base no se reproducen en la informacion disponible. El adaptador en si es un conjunto de matrices LoRA de bajo rango aplicadas a las capas del modelo base, entrenadas mediante SFT con las librerias TRL y Unsloth segun las etiquetas del repositorio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO, ni los hiperparametros concretos (rango LoRA, alpha, learning rate, numero de epocas). La model card no incluye seccion de datos ni de procedimiento cumplimentada. La unica referencia tecnica explicita es la cita a Lacoste et al. (2019) sobre el calculo de emisiones, que aparece en la plantilla por defecto y no aporta informacion sobre el entrenamiento real.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Gemma 3 4B IT.
- Razonamiento matematico a nivel escolar, presumiblemente en ucraniano segun el nombre del adaptador, aunque no hay evaluacion que lo confirme.
- Soporte multilingue limitado al que ofrezca el modelo base (no documentado en este repositorio).
- No hay evidencia de soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- No hay evidencia de vision, audio ni modo de razonamiento extendido (etiquetas think) en este adaptador.
- El adaptador requiere cargarse junto al modelo base; no es un modelo autonomo.

## Casos de uso

- Prototipado de tutoria matematica escolar en ucraniano: el adaptador puede combinarse con el modelo base para responder ejercicios de aritmetica y algebra de nivel educativo, aunque la ausencia de evaluacion exige validacion manual previa.
- Investigacion sobre adaptacion de bajo rango: sirve como ejemplo reproducible de un pipeline PEFT + TRL + Unsloth sobre un modelo de 4B, util para estudiar el coste y los artefactos de un SFT ligero.
- Experimentacion con modelos pequenos multilingues: al ocupar solo 0,2 GB, el adaptador se puede intercambiar rapidamente sobre el mismo modelo base para comparar dominios (matematicas, lengua, historia) en entornos de investigacion.
- Generacion de material didactico de apoyo: con validacion humana, puede producir borradores de problemas y soluciones paso a paso para profesores que preparan ejercicios en ucraniano.
- Fine-tuning incremental sobre dominio educativo: el adaptador puede servir de punto de partida (continued SFT) para incorporar nuevos temas o niveles educativos sin reentrenar el modelo base completo.
- Evaluacion de riesgos de alucinacion en dominios factuales: util para medir hasta que punto un SFT pequeno sobre matematicas introduce errores de calculo o respuestas inventadas en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base de 4B requiere aproximadamente 8 GB en bf16/fp16, 4-5 GB en cuantizacion de 4 bits y 2,5-3 GB en 3 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4); para cuantizacion de 4 bits basta con 6-8 GB (RTX 3060, RTX 4060, T4).
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en bf16.
- Opciones de despliegue: transformers + PEFT (carga del adaptador sobre el modelo base), vLLM (con soporte de adaptadores LoRA), TGI, llama.cpp/Ollama tras fusionar el adaptador en el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles; al ser un modelo de 4B se espera un throughput moderado-alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-school-math-lora | 4B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador experimental sin documentacion |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | no disponible | Hugging Face | Modelo base del adaptador |
| Gemma 3 4B IT (Google) | 4B | 128K (segun documentacion oficial de Gemma 3) | Gemma Terms of Use | Hugging Face, Kaggle | Modelo original sin ajuste a búlgaro/ucraniano |
| Qwen2.5-3B-Instruct | 3B | 32K | Apache 2.0 | Hugging Face | Alternativa multilingue con licencia permisiva |

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos estan sin cumplimentar, lo que impide verificar el dataset, el procedimiento y la calidad del ajuste.
- Licencia no declarada: no se puede asumir uso comercial permitido; ademas, la licencia del modelo base (Gemma Terms of Use) impone sus propias restricciones que el adaptador hereda.
- Riesgo alto de alucinacion en matematicas: un SFT ligero sobre un modelo de 4B no garantiza correccion aritmetica; no hay evaluacion que lo respalde.
- Idiomas no documentados: el nombre sugiere ucraniano, pero no hay confirmacion oficial ni cobertura declarada.
- Cero descargas y cero likes: sin validacion por parte de la comunidad, no hay evidencia de que el adaptador funcione segun lo esperado.
- No es un modelo autonomo: requiere el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 y la libreria PEFT 0.21.2 o compatible.
- Repositorio de 0,2 GB: solo contiene el adaptador; no incluye tokenizer, configuracion ni pesos fusionados.
- Fecha de creacion futura (2026-12-10): metadato anomalo que sugiere un repositorio de prueba o generado automaticamente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/DarynaHor/MamayLM-4B-ukr-school-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Paper de referencia citado en la plantilla (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
