# matrixportalx/Krea-R-Turbo-npu

## Resumen

Krea-R-Turbo-npu es un paquete de pesos cuantizados en GGUF preparado por matrixportalx para ejecutar el modelo de generacion de imagenes Krea-R-Turbo en la unidad de procesamiento neuronal (NPU) Hexagon de SoCs Snapdragon mediante la ruta NPU de stable-diffusion.cpp. Se trata de una adaptacion de ingenieria sobre el modelo original realrebelai/Krea-R-Turbo, que combina Krea 2 Turbo con dos LoRA de estilo fotorrealista. El paquete incluye tres artefactos: el modelo de difusion DiT (diffusion_model.gguf), el codificador de texto Qwen3-VL-4B en Q4_0 (llm.gguf) y el VAE de Wan 2.1 (vae.safetensors).

Los metadatos del Hub declaran 12.820.073.036 parametros de pesos completos en el repositorio (17,5 GB en total), cifra que corresponde al conjunto de los ficheros GGUF y al VAE, no a un modelo de lenguaje unico. La relevancia es practica: permite inferencia de un modelo DiT de 12,8 mil millones de parametros en dispositivos moviles con Snapdragon, sin GPU dedicada, a costa de una cuantizacion agresiva (Q4_0) y de una licencia comunitaria restrictiva.

El repositorio se mantiene como espejo para garantizar que las aplicaciones de matrixportalx accedan a los ficheros aunque los repositorios de origen desaparezcan o se privaticen. No consta pipeline ni idiomas documentados en el Hub, y el autor advierte explicitamente que las aplicaciones que lo usen deben aplicar un filtro de contenido adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para generacion de imagen, con codificador de texto Qwen3-VL-4B y VAE de Wan 2.1 |
| Parametros totales | 12.820.073.036 (agregado de pesos declarado por el Hub para el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0 (DiT, reconvertido desde Q8_0) y Q4_0 (codificador de texto Qwen3-VL-4B); VAE en safetensors |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license (licencia comunitaria, enlazada en https://krea.ai/krea-2-licensing) |
| Formato de pesos | GGUF (stable-diffusion.cpp) y safetensors (VAE) |

## Arquitectura y entrenamiento

El componente principal es un modelo de difusion de arquitectura DiT tomado de realrebelai/Krea-R-Turbo en su variante Q8_0 (revision `a9f16f4a0773`), que a su vez integra Krea 2 Turbo con dos LoRA de estilo fotorrealista. Para este paquete se ha recuantizado el DiT de Q8_0 a Q4_0 y se han convertido los tensores BF16 a F16, ademas de dividir la proyeccion `mlp.down` para adaptarse al Snapdragon 8 Gen 2. El condicionamiento textual se realiza con un Qwen3-VL-4B cuantizado a Q4_0 (heredado de matrixportalx/Krea-2-Turbo-npu, revision `f5793e3cbcf8`) y la decodificacion latente con un VAE de Wan 2.1 en safetensors.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base se sometio a RLHF, DPO u otras tecnicas de ajuste por preferencias. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. La unica transformacion documentada respecto al modelo original es la recuantizacion y la division de tensores descrita, con la afirmacion de que no se modifico nada mas.

## Capacidades

- Generacion de imagenes a partir de descripcion textual (text-to-image) mediante DiT.
- Estilos fotorrealistas incorporados por dos LoRA sobre Krea 2 Turbo.
- Condicionamiento con descripciones largas y detalladas gracias al codificador de texto Qwen3-VL-4B, que es un modelo multimodal de 4 mil millones de parametros.
- Ejecucion en NPU Hexagon de Snapdragon 8 Gen 2 a traves de stable-diffusion.cpp.
- No se documentan tool calling, function calling, soporte de agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidad multimodal de vision indirecta: solo a traves del codificador Qwen3-VL-4B; no se documenta su uso efectivo en el paquete.

## Casos de uso

- Generacion de imagenes on-device en movil: ejecutar el DiT directamente en la NPU de un Snapdragon 8 Gen 2 permite crear imagenes sin conexion y sin enviar prompts a la nube; el paquete ya trae los tensores adaptados a esa ruta.
- Prototipado de apps de creacion visual para Android: integrar stable-diffusion.cpp con los tres ficheros del repositorio para generar imagenes de estilo fotorrealista en una aplicacion nativa de escritorio o movil.
- Fondos y recursos graficos personalizados para una app: usar los LoRA de estilo fotorrealista para mantener coherencia visual entre imagenes generadas por los usuarios.
- Generacion de imagenes para entornos sin GPU: el paquete Q4_0 reduce los requisitos de memoria respecto al modelo original Q8_0 y encaja en dispositivos con memoria unificada y NPU dedicada.
- Publicacion de articulos o demos tecnicas: reproducir experimentos de cuantizacion agresiva (Q8_0 a Q4_0) y evaluar la perdida de calidad en un DiT de 12,8 mil millones de parametros.
- Archivado reproducible de un pipeline de difusion: como espejo de los tres artefactos, permite reconstruir el mismo flujo aunque se eliminen los repositorios de origen.
- Generacion de imagenes para marca con filtrado de contenido: usar el modelo en un servicio que aplique su propio filtro de seguridad, tal como exige la advertencia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita; el repositorio ocupa 17,5 GB, y el DiT en Q4_0 mas el Qwen3-VL-4B en Q4_0 reducen la huella respecto a Q8_0, pero no se documenta la memoria de inferencia.
- GPU recomendadas: el paquete esta orientado a NPU Hexagon de Snapdragon, en concreto Snapdragon 8 Gen 2 por la division de `mlp.down`; no se recomiendan GPUs concretas.
- GPU consumer: no procede segun la documentacion; el uso previsto es NPU, aunque por formato GGUF podria cargarse con herramientas compatibles sin datos de rendimiento.
- Despliegue: stable-diffusion.cpp en la ruta Hexagon NPU; el formato GGUF abre la puerta a llama.cpp y similares, pero no se documenta soporte de vLLM, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Krea-R-Turbo-npu (este) | 12.820.073.036 agregados | no disponible | krea-2-community-license | GGUF + safetensors en HF | DiT en Q4_0, codificador Qwen3-VL-4B Q4_0, adaptado a Snapdragon 8 Gen 2 |
| realrebelai/Krea-R-Turbo | no disponible | no disponible | no disponible en esta informacion | HF | Modelo de origen en Q8_0 con los dos LoRA de estilo fotorrealista |
| matrixportalx/Krea-2-Turbo-npu | no disponible | no disponible | no disponible en esta informacion | HF | Paquete base para NPU del que se heredan llm.gguf y vae.safetensors |
| Krea 2 Turbo | no disponible | no disponible | no disponible en esta informacion | no disponible | Modelo base indicado por el autor del paquete |

## Limitaciones y advertencias

- La cuantizacion Q4_0 sobre un DiT suele degradar detalles finos, texturas y coherencia de estructuras, frente al Q8_0 original; no hay evaluacion cualitativa publicada que cuantifique esa perdida.
- La licencia krea-2-community-license es "other" en el Hub y remite a https://krea.ai/krea-2-licensing; no se conoce en esta informacion si permite uso comercial, por lo que debe revisarse antes de produccion.
- El autor indica explicitamente que las aplicaciones que lo usan deben aplicar un filtro de contenido adecuado, lo que implica que el modelo puede generar contenido inapropiado sin filtro externo.
- La division de `mlp.down` esta hecha para Snapdragon 8 Gen 2; en otras plataformas o SoCs puede no funcionar sin reconvertir el tensor.
- El repositorio se mantiene como espejo de terceros; la trazabilidad depende de las revisiones citadas (`a9f16f4a0773`, `f5793e3cbcf8`) y de que los repositorios de origen sigan accesibles o referenciados.
- El DiT proviene de un modelo base con LoRA de estilo fotorrealista; su sesgo de estilo no se documenta ni se evalua.
- No hay informacion sobre context length, idiomas, parametros activos, latencia ni throughput, por lo que el dimensionamiento en produccion requiere medirlo en el dispositivo objetivo.
- Los metadatos de 12,8 mil millones de parametros son un agregado del Hub y no deben interpretarse como un unico modelo transformer con esa cifra.
- Existe riesgo de alucinacion en el condicionamiento textual y de incoherencia de composicion tipica de los modelos de difusion; no se han publicado pruebas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matrixportalx/Krea-R-Turbo-npu
- Modelo de origen del DiT: https://huggingface.co/realrebelai/Krea-R-Turbo
- Paquete base para NPU: https://huggingface.co/matrixportalx/Krea-2-Turbo-npu
- Perfil del autor: https://huggingface.co/matrixportalx
- Enlace de licencia: https://krea.ai/krea-2-licensing
