# joey00072/ohara-d28-a1b-mid1

## Resumen

ohara-d28-a1b-mid1 es un checkpoint de preentrenamiento de la primera fase (stage-1, contexto de 4k) del modelo ohara, una arquitectura hibrida causal encoder-decoder desarrollada por el usuario joey00072. Se trata de un modelo base, no ajustado por instrucciones, con 23,85 mil millones de parametros totales y aproximadamente 0,98 mil millones de parametros activos en la matriz troncal (1,25 mil millones incluyendo la cabeza LM). Emplea una mezcla de expertos (MoE) de 256 expertos con enrutamiento top-8 mas un experto compartido.

El modelo combina varias innovaciones arquitectonicas: atencion con ventana deslizante (SWA), atencion global puenteada por KV, atencion token-sparse, residuos mHC y memoria de n-gramas. Usa el tokenizador de Qwen3 y se distribuye en formato safetensors con la libreria propia ohara, lo que implica que requiere el codigo del repositorio del autor para cargarse.

El checkpoint corresponde al paso 14128, con aproximadamente 100 mil millones de tokens procesados (99.996.401.664) y una perdida de entrenamiento de 1,3997 nats. Su relevancia es principalmente como material de investigacion sobre arquitecturas hibridas y MoE de gran escala; al ser un checkpoint de preentrenamiento sin ajuste, no esta pensado para uso directo en produccion sin un post-entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida causal encoder-decoder (ohara_hybrid): SWA + atencion global puenteada por KV + atencion token-sparse, residuos mHC, memoria de n-gramas, MoE |
| Parametros totales | 23.846.942.486 (23,85B) |
| Parametros activos | ~0,98B en la matriz troncal; 1,25B incluyendo la cabeza LM |
| Longitud de contexto | 4096 tokens (stage-1) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria ohara) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido causal encoder-decoder etiquetado como `ohara_hybrid`. Incorpora atencion con ventana deslizante (SWA) combinada con atencion global puenteada por KV y atencion token-sparse, lo que busca reducir el coste computacional de la atencion manteniendo acceso a informacion de largo alcance. Ademas, usa residuos mHC y un mecanismo de memoria de n-gramas. La capa MoE cuenta con 256 expertos con enrutamiento top-8 mas un experto compartido, lo que explica la gran diferencia entre parametros totales (23,85B) y activos (~1B).

El entrenamiento corresponde a la fase 1 de preentrenamiento con contexto de 4096 tokens. El checkpoint esta en el paso 14128, con 99.996.401.664 tokens procesados (marcador de hito del 100 %) y una perdida de entrenamiento de 1,3997 nats. No se especifica en la informacion disponible la composicion del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El modelo base no esta ajustado por instrucciones.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y modelado de lenguaje general (no verificado con benchmarks en la informacion disponible).
- Capacidad potencial de codigo y matematicas por el preentrenamiento, sin datos de evaluacion disponibles.
- Soporte de tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible (requiere post-entrenamiento).
- Capacidades multilingues: no disponible (tokenizador Qwen3, idiomas no declarados).
- Capacidades especiales: memoria de n-gramas y atencion hibrida; no se declaran modos de razonamiento ni vision/audio.

## Casos de uso

- Investigacion en arquitecturas hibridas: el modelo sirve como banco de pruebas para estudiar el comportamiento de SWA, atencion global puenteada por KV y atencion token-sparse en tareas de modelado de lenguaje, gracias a que expone checkpoints intermedios por pasos.
- Estudio de eficiencia de MoE: con 256 expertos top-8 y ~1B parametros activos frente a 23,85B totales, es util para analizar el equilibrio entre capacidad y coste de inferencia en configuraciones de mezcla de expertos.
- Punto de partida para post-entrenamiento: al ser un checkpoint base, puede usarse como inicializacion para fine-tuning supervisado o DPO en dominios concretos, aunque requiere el stack ohara.
- Analisis de memoria de n-gramas: permite evaluar empiricamente el impacto del mecanismo de memoria de n-gramas en la coherencia de textos largos dentro de la ventana de 4k.
- Reproducibilidad de entrenamiento: los checkpoints `step-NNNNNN` y las etiquetas `pre_decay` y `final` facilitan estudios de dinamica de entrenamiento y curvas de perdida.
- Experimentacion con tokenizador Qwen3: al reutilizar dicho tokenizador, se puede comparar el rendimiento del modelo frente a modelos Qwen3 en tareas controladas, aislando el efecto de la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de entrenamiento de 1,3997 nats en el paso 14128 tras ~100 mil millones de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: con 23,85B parametros totales en safetensors, en precision completa (fp16/bf16) se requieren del orden de 48 GB solo para pesos; en cuantizacion de 8 bits ~24 GB y en 4 bits ~12-14 GB (estimaciones teoricas, no verificadas para esta arquitectura).
- GPU recomendadas: A100 80 GB o H100 80 GB para precision completa; RTX 4090 (24 GB) podria alojar cuantizaciones de 8 bits o inferiores, sujeto a soporte del runtime ohara.
- Cabe en GPU de consumo: probablemente en cuantizaciones de 4-8 bits, pero depende de la implementacion de la atencion hibrida y del enrutamiento MoE, no confirmado.
- Opciones de despliegue: la model card solo documenta carga mediante `ohara.pretrain.export.load_hf` del repositorio github.com/joey00072/ohara. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ohara-d28-a1b-mid1 | 23,85B | ~0,98B (1,25B con LM head) | 4096 | no disponible | Hugging Face (libreria ohara) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento (stage-1) sin ajuste por instrucciones: no es adecuado para uso conversacional directo ni para seguir instrucciones.
- Contexto limitado a 4096 tokens, insuficiente para tareas que requieran ventanas largas.
- Licencia no declarada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no declarados; el tokenizador Qwen3 sugiere cobertura multilingue, pero no esta verificado.
- Riesgo de alucinacion y sesgos propio de un modelo base sin alineamiento (sin RLHF/DPO documentado).
- Dependencia del stack propietario ohara: la carga requiere el repositorio del autor, lo que limita la portabilidad a ecosistemas estandar.
- Tamano del repositorio de 202 GB y ausencia de cuantizaciones publicadas, lo que complica el despliegue en hardware modesto.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/joey00072/ohara-d28-a1b-mid1
- Repositorio GitHub: https://github.com/joey00072/ohara
