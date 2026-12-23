# bdubxdev/GLM-4.7-5.3-FlashDistill-MCFT-GGUF

## Resumen

GLM-4.7-5.3-FlashDistill-MCFT-GGUF es un fine-tune del modelo base unsloth/GLM-4.7-Flash, desarrollado por el usuario bdubxdev. Se trata de un ajuste LoRA (r=32, alpha=64) aplicado sobre las proyecciones de atencion y de expertos compartidos, posteriormente fusionado, y entrenado sobre el conjunto de destilacion `bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset`. El modelo pertenece a la familia Glm4MoeLite, una arquitectura MoE de la clase de 30.000 millones de parametros, y se distribuye unicamente en formato GGUF con cinco niveles de cuantizacion.

La relevancia de esta ficha radica en su orientacion practica: el autor publica una escalera de cuantizaciones que abarca desde F16 (62,47 GB) hasta Q4_K_M (18,91 GB), lo que permite desplegar el modelo en estaciones de trabajo con GPU de consumo de gama alta o en servidores con VRAM moderada. El modelo esta pensado para generacion de texto conversacional y ha sido validado mediante pruebas de humo sobre el nivel Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Glm4MoeLite (MoE, exportada como familia `deepseek2` en GGUF) |
| Parametros totales | Clase 30B (dato declarado por el autor; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens durante el entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (transformers / llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/GLM-4.7-Flash, una arquitectura Glm4MoeLite de tipo Mixture-of-Experts de la clase de 30.000 millones de parametros. Sobre ella se aplico un ajuste LoRA con rango 32 y alpha 64 en las proyecciones de atencion y en las proyecciones de los expertos compartidos, que posteriormente se fusiono en los pesos base. El entrenamiento se realizo durante 2 epocas con tasa de aprendizaje 2e-4 con decaimiento coseno, longitud de contexto de 4096 tokens, precision bf16 y un conjunto de validacion de 50 filas.

El conjunto de datos de destilacion utilizado es `bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset`. La perdida final de entrenamiento fue de 1,155 y la perdida final de evaluacion de 1,231 en la epoca 2. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o tecnicas de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento y respuesta a instrucciones derivadas del proceso de destilacion.
- Capacidad de codigo y matematicas: no documentada explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.
- Vision y audio: no disponibles.
- Compatibilidad con llama.cpp, Ollama y LM Studio mediante el formato GGUF.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno con una ventana de 4096 tokens, adecuada para sesiones de chat de longitud moderada en entornos sin conexion a la nube.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (18,91 GB) permite ejecutar el modelo en tarjetas de 24 GB de VRAM, como una RTX 4090, con llama.cpp u Ollama.
- Prototipado rapido de aplicaciones de texto: al estar disponible en GGUF y ser compatible con LM Studio, se puede integrar en flujos de prueba sin infraestructura de servidores dedicada.
- Experimentacion con destilacion y fine-tuning: el modelo sirve como referencia para investigar el efecto de la destilacion sobre modelos MoE de la familia GLM, dado que el dataset y la receta de entrenamiento son publicos.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, evita el envio de datos a APIs externas, lo que resulta util en prototipos con datos sensibles.
- Evaluacion comparativa de cuantizaciones: la escalera de cinco niveles permite medir el impacto de la cuantizacion en calidad y latencia sobre una misma base ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida de entrenamiento (1,155) y de evaluacion (1,231) en la epoca 2, junto con la confirmacion de que el nivel Q4_K_M supera las pruebas de humo de generacion coherente.

## Requisitos de hardware

- VRAM estimada para inferencia segun el autor: Q4_K_M ~24 GB, Q5_K_M ~28 GB, Q6_K ~32 GB, Q8_0 ~40 GB, F16 requiere el modelo completo en precision de 16 bits (62,47 GB de archivo).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o superior; para Q5_K_M y Q6_K, GPU de 32 GB o mas como A100 40 GB o H100; para Q8_0 y F16, A100 80 GB o H100.
- Cabe en GPU de consumo: si, en el nivel Q4_K_M con tarjetas de 24 GB; los niveles superiores requieren GPU de gama profesional o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio; el formato GGUF es compatible con estas herramientas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. El unico modelo relacionado citado por el autor es el fine-tune hermano `bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF`, del que no se ofrecen parametros, contexto ni rendimiento comparables.

## Limitaciones y advertencias

- La licencia es "other" y no se especifican los terminos concretos; es necesario revisar el archivo de licencia antes de cualquier uso comercial.
- El recuento de parametros (clase 30B) no esta verificado por el autor y no debe inferirse el tamano de los pesos ni la VRAM a partir de el.
- La longitud de contexto de entrenamiento es de 4096 tokens; no se documenta el contexto nativo del modelo base ni su comportamiento mas alla de esa ventana.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion.
- El conjunto de validacion es muy pequeno (50 filas), por lo que las metricas de evaluacion tienen una fiabilidad limitada.
- Solo se ha validado la generacion coherente en el nivel Q4_K_M; los demas niveles no tienen pruebas de humo documentadas.
- El modelo esta orientado a generacion de texto conversacional; no se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/bdubxdev/GLM-4.7-5.3-FlashDistill-MCFT-GGUF
- Modelo base: https://huggingface.co/unsloth/GLM-4.7-Flash
- Dataset de entrenamiento: https://huggingface.co/datasets/bdubxdev/GLM-5.3-Flash-Distill-MCFT-Dataset
- Fine-tune hermano: https://huggingface.co/bdubxdev/DeepGLM-R1-5.3-FlashDistill-Qwen3-8B-MCFT-GGUF
