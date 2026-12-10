# aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L16-pretrain

## Resumen

`preln-muon-lr5e-3-llama-400M-L16-pretrain` es un checkpoint de entrenamiento previo (pretrain) de un modelo de lenguaje causal de aproximadamente 400 millones de parametros, publicado por el usuario `aspect-ratio-scaling`. El modelo sigue una arquitectura tipo Llama con normalizacion pre-LayerNorm (preln) y ha sido entrenado con el optimizador Muon a una tasa de aprendizaje de 5e-3. El identificador sugiere un estudio sobre el efecto del aspect ratio en el entrenamiento, probablemente vinculado a la profundidad de la red (L16 indica 16 capas).

Se trata de un checkpoint distribuido en bruto (raw distributed checkpoint) generado con la libreria `olmo-core`, no de un export listo para `from_pretrained()`. El repositorio contiene unicamente el estado del paso 7600 del entrenamiento, junto con el tokenizer, y esta pensado para reproducibilidad y conversion posterior. No incluye datos de evaluacion, model card descriptiva ni informacion sobre el dataset de entrenamiento.

Su relevancia es principalmente para investigadores interesados en experimentos de scaling, optimizadores alternativos (Muon frente a AdamW) y estudios de arquitectura con OLMo-core. No es un modelo orientado a produccion ni a uso directo por parte de desarrolladores finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama con pre-LayerNorm (preln) |
| Parametros totales | ~400M (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en bruto, sin versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | checkpoint distribuido OLMo-core (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 16 capas (L16) y normalizacion pre-LayerNorm, siguiendo el esquema de Llama. Se ha entrenado con el optimizador Muon, una variante de descenso por gradiente con ortogonalizacion de actualizaciones, a una tasa de aprendizaje de 5e-3. El checkpoint corresponde al paso 7600 del entrenamiento previo, sin que se especifiquen el numero total de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La infraestructura de entrenamiento es `olmo-core`, la libreria del Allen Institute for AI para entrenamiento de modelos abiertos. El checkpoint se distribuye en formato distribuido en bruto, preservando el layout original para permitir su carga con utilidades como `load_model_and_optim_state()`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal basica (modelo de lenguaje decoder-only).
- Razonamiento y generacion de codigo: capacidades no evaluadas ni documentadas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- Uso previsto: investigacion y reproduccion de experimentos de entrenamiento, no uso en produccion.

## Casos de uso

- Reproduccion de experimentos de scaling: cargar el checkpoint con `load_model_and_optim_state()` para continuar o replicar el entrenamiento con OLMo-core y comparar el efecto del optimizador Muon frente a AdamW.
- Estudio de optimizadores alternativos: analizar el impacto de Muon con lr 5e-3 en la convergencia de un modelo de 400M y 16 capas, midiendo perdida y estabilidad a lo largo del entrenamiento.
- Investigacion sobre aspect ratio y profundidad: usar el checkpoint como punto de partida para experimentos que varian la relacion entre dimension oculta y numero de capas (L16).
- Conversion a formatos estandar: transformar el checkpoint distribuido a safetensors o GGUF para su uso con frameworks de inferencia, una vez desarrollado el script de conversion.
- Fine-tuning academico: emplear el modelo como base para tareas downstream en entornos de investigacion con recursos limitados, dado su tamano de 400M.
- Benchmarking interno de infraestructura: usar el checkpoint para validar pipelines de carga distribuida y utilidades de OLMo-core en entornos de computo cientifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~400M en precision FP16, se requeririan aproximadamente 0,8 GB solo para pesos, mas memoria para activaciones y KV cache; en cuantizacion de 8 bits o 4 bits el requisito se reduciria a la mitad o un cuarto, respectivamente (estimacion no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asi como en A100/H100 para entrenamiento o carga del checkpoint distribuido.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 400M, aunque el formato de checkpoint distribuido requiere utilidades especificas de OLMo-core.
- Opciones de despliegue: OLMo-core para carga del checkpoint; para inferencia seria necesaria conversion previa a safetensors y uso de vLLM, llama.cpp, Ollama o TGI (no documentado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| preln-muon-lr5e-3-llama-400M-L16-pretrain | ~400M | no disponible | no disponible | checkpoint OLMo-core en bruto | Hugging Face (0 descargas) |
| OLMo 1B (Allen Institute for AI) | ~1B | 2048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| TinyLlama 1.1B | ~1.1B | 2048 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente usado |
| Pythia 410M (EleutherAI) | ~410M | 2048 tokens | Apache 2.0 | safetensors | Hugging Face, ampliamente usado |

Los modelos comparables son referencias de la misma categoria por tamano; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo listo para produccion: es un checkpoint distribuido en bruto que requiere utilidades de OLMo-core para su carga.
- No se ha publicado informacion sobre sesgos, alucinacion o calidad de generacion.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento linguistico.
- La licencia no esta disponible, por lo que se desconoce si permite uso comercial.
- El checkpoint corresponde a un unico paso (step7600) de un entrenamiento previo, sin fine-tuning ni alineacion (RLHF/DPO), por lo que es previsible un comportamiento poco alineado si se usa directamente.
- No incluye el directorio `wandb/`, por lo que las curvas de entrenamiento no estan disponibles en el repositorio.
- El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta el dataset de entrenamiento, lo que limita la evaluacion de riesgos de contaminacion o sesgo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aspect-ratio-scaling/preln-muon-lr5e-3-llama-400M-L16-pretrain
- Libreria OLMo-core (referencia del ecosistema): https://github.com/allenai/OLMo-core
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
