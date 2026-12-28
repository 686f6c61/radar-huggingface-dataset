# Ambarella/TopFormer

## Resumen

TopFormer-B es una variante del modelo TopFormer (Token Pyramid Transformer), una arquitectura de vision por computador disenada para dispositivos moviles y de borde (edge). El modelo original fue desarrollado por el grupo hustvl y ha sido empaquetado y optimizado por Ambarella para su despliegue en sus chips de procesamiento de imagen y vision (N1-655, X7, CV7, CV72 y CV75). Su objetivo es ofrecer un equilibrio entre precision y eficiencia computacional en tareas de clasificacion de imagenes y como backbone para tareas downstream.

La relevancia actual del modelo radica en su enfoque de piramide de tokens, que fusiona progresivamente representaciones locales y globales manteniendo un coste computacional bajo. Esto lo hace adecuado para aplicaciones en tiempo real con restricciones de latencia y consumo energetico, como camaras inteligentes, sistemas de vigilancia y dispositivos IoT.

El repositorio de Hugging Face contiene pesos optimizados para el SDK Cooper de Ambarella en dos variantes de compresion (Amba_optimized y Activation_fp16) para cada uno de los cinco dispositivos soportados. La resolucion de entrada de referencia es 3x512x512 y el peso original corresponde al checkpoint TopFormer-B_512x512_4x8_160k entrenado con 160k iteraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token Pyramid Transformer (vision transformer jerarquico) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, resolucion 512x512) |
| Tipos de cuantizacion | Amba_optimized, Activation_fp16 |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | .bin (formato propietario Ambarella); pesos PyTorch originales en el enlace externo |

## Arquitectura y entrenamiento

TopFormer emplea una arquitectura de transformer de piramide de tokens que procesa imagenes a distintas escalas. A diferencia de los Vision Transformers clasicos que operan sobre una unica resolucion, TopFormer construye una piramide de tokens donde la informacion local y global se combina de forma progresiva. Esto permite capturar tanto detalles finos como contexto semantico amplio con un coste computacional reducido, lo que resulta adecuado para hardware con recursos limitados.

El checkpoint de referencia es TopFormer-B_512x512_4x8_160k, entrenado con 160k iteraciones a una resolucion de 512x512. El modelo esta pensado para clasificacion de imagenes y como backbone para tareas downstream (segmentacion, deteccion, etc.). No se dispone en la informacion proporcionada de detalles sobre la composicion del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO, ya que se trata de un modelo de vision y no de lenguaje.

Los pesos incluidos en el repositorio han sido optimizados por Ambarella para su SDK Cooper (version 3.0.0) y Cooper Foundry (version 3.0), con dos esquemas de compresion: Amba_optimized (optimizacion propietaria de Ambarella) y Activation_fp16 (activaciones en fp16).

## Capacidades

- Clasificacion de imagenes a resolucion 512x512.
- Actua como backbone para tareas downstream de vision por computador (segmentacion, deteccion, etc.).
- Optimizado para inferencia en hardware de borde con restricciones de latencia y consumo energetico.
- Compatible con los chips de Ambarella N1-655, X7, CV7, CV72 y CV75 mediante el SDK Cooper.
- No soporta generacion de texto, codigo, matematicas ni capacidades linguisticas (es un modelo puramente de vision).
- No dispone de soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de imagenes en camaras de vigilancia: el modelo procesa fotogramas a 512x512 y clasifica escenas o objetos en tiempo real directamente en el chip Ambarella, evitando el envio de video a la nube y reduciendo la latencia y el ancho de banda.
- Backbone para segmentacion en dispositivos IoT: al ser un transformer jerarquico ligero, puede usarse como extractor de caracteristicas para modelos de segmentacion semantica en dispositivos con recursos limitados.
- Sistemas de vision para automocion: los chips CV7, CV72 y CV75 de Ambarella estan orientados a aplicaciones de automocion y seguridad, donde TopFormer-B puede ejecutar tareas de percepcion con bajo consumo.
- Deteccion de objetos en tiempo real en camaras inteligentes: con resolucion 512x512 y pesos optimizados, el modelo permite inferencia de baja latencia en hardware embebido sin necesidad de GPU.
- Procesamiento de imagen en el borde para aplicaciones industriales: inspeccion de calidad o monitorizacion de entornos donde no hay conectividad a la nube y se requiere clasificacion local.
- Investigacion en eficiencia de transformers de vision: el modelo sirve como referencia para estudiar el equilibrio precision-eficiencia en arquitecturas de piramide de tokens, con pesos originales disponibles para reproducir experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El paper original (arXiv:2204.05525) contiene resultados de referencia, pero no se han incluido en la informacion proporcionada para esta ficha.

## Requisitos de hardware

- El modelo esta disenado para ejecutarse en los chips de Ambarella N1-655, X7, CV7, CV72 y CV75, no en GPU de proposito general.
- No se dispone de estimaciones de VRAM porque el despliegue objetivo es en hardware embebido especializado, no en GPU convencionales.
- No hay informacion sobre si cabe en GPU de consumo (RTX 4090, etc.); los pesos son especificos del formato .bin de Ambarella y requieren el SDK Cooper para su ejecucion.
- Opciones de despliegue: SDK Cooper 3.0.0 y Cooper Foundry 3.0 de Ambarella. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopFormer-B (Ambarella) | no disponible | 512x512 | no disponible | Hugging Face (pesos .bin para chips Ambarella) |
| MobileViT | no disponible | variable | no disponible | Repositorios publicos |
| EfficientFormer | no disponible | variable | no disponible | Repositorios publicos |
| LeViT | no disponible | variable | no disponible | Repositorios publicos |

No se dispone de datos suficientes en la informacion proporcionada para realizar una comparativa cuantitativa fiable con alternativas. Los modelos citados son arquitecturas de vision eficientes comparables en concepto, pero no se han incluido sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia antes de usar el modelo en produccion.
- Los pesos del repositorio estan en formato .bin propietario de Ambarella y requieren el SDK Cooper para su ejecucion; no son directamente utilizables en frameworks estandar como PyTorch o ONNX sin conversion.
- El modelo es de vision exclusivamente; no soporta tareas de lenguaje, razonamiento simbolico ni generacion de texto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en el sentido de errores de clasificacion) ni limitaciones de dominio del entrenamiento.
- La resolucion de entrada esta fijada en 512x512; entradas de otra resolucion pueden requerir redimensionado y afectar al rendimiento.
- El repositorio tiene muy pocas descargas (46) y ningun like, lo que sugiere un uso limitado y poca validacion comunitaria.
- No se han publicado benchmarks en la informacion disponible, por lo que no se puede verificar el rendimiento real frente a las afirmaciones de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ambarella/TopFormer
- Paper original: https://arxiv.org/abs/2204.05525
- Repositorio de referencia: https://github.com/hustvl/TopFormer
- Pesos originales: https://drive.google.com/file/d/1m7CxYKWAyJzl5W3cj1vwsW4DfqAb_rqz/view?usp=sharing
- Pesos N1-655 Amba_optimized: https://huggingface.co/Ambarella/TopFormer/blob/main/n1-655_topformer_base_amba_optimized.bin
- Pesos N1-655 Activation_fp16: https://huggingface.co/Ambarella/TopFormer/blob/main/n1-655_topformer_base_act16.bin
- Pesos X7 Amba_optimized: https://huggingface.co/Ambarella/TopFormer/blob/main/x7_topformer_base_amba_optimized.bin
- Pesos X7 Activation_fp16: https://huggingface.co/Ambarella/TopFormer/blob/main/x7_topformer_base_act16.bin
- Pesos CV7 Amba_optimized: https://huggingface.co/Ambarella/TopFormer/blob/main/cv7_topformer_base_amba_optimized.bin
- Pesos CV7 Activation_fp16: https://huggingface.co/Ambarella/TopFormer/blob/main/cv7_topformer_base_act16.bin
- Pesos CV72 Amba_optimized: https://huggingface.co/Ambarella/TopFormer/blob/main/cv72_topformer_base_amba_optimized.bin
- Pesos CV72 Activation_fp16: https://huggingface.co/Ambarella/TopFormer/blob/main/cv72_topformer_base_act16.bin
- Pesos CV75 Amba_optimized: https://huggingface.co/Ambarella/TopFormer/blob/main/cv75_topformer_base_amba_optimized.bin
- Pesos CV75 Activation_fp16: https://huggingface.co/Ambarella/TopFormer/blob/main/cv75_topformer_base_act16.bin
