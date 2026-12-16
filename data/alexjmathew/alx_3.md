# ALEXJMATHEW/ALX_3

## Resumen

ALX_3 es un adaptador LoRA de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario ALEXJMATHEW. Su objetivo es especializar un modelo de lenguaje de 2.000 millones de parametros en el dominio del sonar, el procesado digital de senales (DSP) y areas cientificas y de ingenieria relacionadas, mejorando su capacidad para seguir instrucciones tecnicas y explicar conceptos de procesado de senales.

El modelo se distribuye unicamente como adaptador PEFT (no como pesos completos), con un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja que solo se almacenan los pesos de bajo rango. El entrenamiento empleo 29.134 pares instruccion-respuesta, con un 49 % de contenido cientifico y un 22 % de programacion, y configuracion LoRA de rango 32 y alpha 64 durante 4 epocas.

Es relevante como ejemplo de especializacion de bajo coste en un dominio tecnico muy concreto (acustica y DSP) mediante LoRA, aunque su adopcion es muy limitada (10 descargas, 0 likes) y carece de benchmarks publicados que permitan validar su calidad frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 2B en el modelo base; adaptador LoRA de rango 32 (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen3.5-2B, un transformer causal de 2.000 millones de parametros. El ajuste se realizo mediante Supervised Fine-Tuning (SFT) con LoRA, actualizando un subconjunto de modulos lineales de la atencion y del MLP: q_proj, k_proj, v_proj, o_proj, up_proj, down_proj y gate_proj. La configuracion de LoRA fue r=32, alpha=64, dropout=0,05, con 4 epocas, learning rate 1,5e-4, scheduler coseno, warmup ratio 0,05, weight decay 0,01, max grad norm 2,0, min learning rate ratio 0,1 y scheduler cycles 0,5.

El dataset de entrenamiento contiene 29.134 ejemplos instruccion-respuesta con la siguiente distribucion: ciencia 49 %, programacion y codigo 22 %, tecnologia 7 %, matematicas 6 %, analisis y visualizacion de datos 4 %, instrucciones how-to 3 %, academico y educacion 3 %, escritura y comunicacion 3 %, gobernanza 1 % y musica 1 %. No se documenta el numero total de tokens, la composicion exacta de las fuentes ni si hubo etapas de RLHF o DPO. La evaluacion se realizo con un conjunto held-out in-distribution y con tareas de dominio adicionales para medir generalizacion, pero los resultados solo se presentan como imagenes (training-metrics.png y win-rates.png) sin cifras textuales.

## Capacidades

- Generacion de texto y seguimiento de instrucciones tecnicas en ingles.
- Explicacion de conceptos fundamentales y avanzados de procesado digital de senales (DSP).
- Descripcion de metodologias de procesado de senales de sonar.
- Asistencia en programacion tecnica e implementacion de algoritmos de senales.
- Interpretacion de algoritmos de procesado de senales y sus aplicaciones.
- Explicaciones de conceptos matematicos y computacionales.
- Soporte de tareas cientificas y de aprendizaje en ingenieria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de documentacion tecnica de DSP: el modelo puede responder preguntas sobre filtrado, transformadas, muestreo y analisis espectral en ingles, aprovechando el 49 % de datos cientificos del entrenamiento.
- Apoyo a ingenieros de sonar: explicacion de tecnicas de beamforming, correlacion y deteccion de blancos, util como borrador inicial que despues revisa un experto.
- Generacion de codigo de procesado de senales: el 22 % de datos de programacion permite pedirle implementaciones en Python de filtros o FFT, que deben verificarse antes de produccion.
- Tutorizacion tecnica: explicaciones paso a paso de conceptos matematicos y computacionales para estudiantes de ingenieria, en un modelo ligero de 2B.
- Prototipado de bajo coste: al ser un adaptador LoRA de 0,1 GB, se puede cargar sobre el base en un portatil con GPU consumer para experimentar con dominios acusticos.
- Clasificacion y resumen de notas tecnicas: resumir documentacion de laboratorio o articulos cientificos en ingles dentro de un pipeline interno de investigacion.
- Base para nuevos ajustes: el adaptador puede servir como punto de partida para fine-tuning adicional en subdominios especificos de acustica.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye graficas de metricas de entrenamiento y de win-rates, pero sin cifras textuales que permitan comparar con MMLU, HumanEval, GSM8K u otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en fp16 requiere aproximadamente 4-5 GB de VRAM; con cuantizacion 8 bits, unos 2,5-3 GB; con 4 bits, alrededor de 1,5-2 GB. El adaptador LoRA anade un overhead minimo (0,1 GB en disco).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en configuraciones cuantizadas en GPUs de 4-6 GB.
- Opciones de despliegue: Hugging Face Transformers con PEFT (flujo documentado por el autor: cargar base, cargar adaptador y merge_and_unload); tambien es posible exportar a GGUF tras fusionar el adaptador para usar con llama.cpp u Ollama, aunque no esta documentado por el autor. vLLM y TGI son viables una vez fusionado el adaptador con el base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALX_3 | 2B (base) + LoRA r=32 | No disponible | DSP, sonar, ciencia | other | Adaptador PEFT en HF |
| Qwen/Qwen3.5-2B | 2B | No disponible | Proposito general | No disponible en la informacion | Modelo base en HF |
| Adaptadores LoRA de dominio publicos | Variable | Variable | Variable | Variable | HF |

La comparativa directa con alternativas especializadas en DSP o sonar no esta disponible en la informacion proporcionada. El unico punto de referencia claro es el modelo base Qwen/Qwen3.5-2B, sobre el que ALX_3 anade especializacion de dominio a cambio de un posible deterioro en capacidades generales.

## Limitaciones y advertencias

- Hereda las limitaciones arquitectonicas y de conocimiento del modelo base Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: el autor advierte de que las respuestas pueden contener explicaciones tecnicas inexactas o codigo generado que requiere verificacion.
- El rendimiento en tareas especificas de sonar depende de la cobertura y calidad del dataset de entrenamiento, no documentado en detalle.
- No debe sustituir la validacion experimental ni la revision por expertos de dominio.
- La generalizacion a conjuntos de datos no vistos y a entornos acusticos reales no esta demostrada.
- Solo soporta ingles, lo que limita su uso en contextos en castellano.
- Licencia "other": no se especifican los terminos exactos de uso comercial; es necesario consultar la licencia del modelo base y del adaptador antes de desplegarlo en produccion.
- Modelo con muy poca traccion (10 descargas, 0 likes) y sin benchmarks numericos publicados; no se recomienda su uso en produccion sin evaluacion propia.
- Al distribuirse como adaptador PEFT, requiere cargar el modelo base por separado, lo que anade una dependencia externa y posibles conflictos de version de Transformers/PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/ALEXJMATHEW/ALX_3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
