# locraftapp/wearact-480p-mlx

## Resumen

WearAct-480p MLX es un paquete de pesos pre-cuantizados en formato MLX affine INT4 (grupo de 64, 3,50 GiB) publicado por locraftapp para su uso en LocAvatar, una aplicación nativa de macOS en Swift. El modelo no es un LLM de texto, sino un sistema de generación de vídeo para *virtual try-on* (probador virtual de ropa) construido sobre un Causal DiT de 5.000 millones de parámetros, un encoder VAE de Wan2.2 y un decoder LightVAE de 64 canales.

La relevancia del paquete reside en que está optimizado para ejecutarse en Apple Silicon mediante el framework MLX, con cuantización INT4 que reduce el peso a 3,50 GiB, lo que permite desplegar un modelo de generación de vídeo de 5B en equipos Mac con memoria unificada. El repositorio ocupa 0,6 GB y no incluye información sobre licencia, idiomas ni pipeline estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal DiT (Diffusion Transformer) de 5B + Wan2.2 VAE Encoder + LightVAE 64-ch Decoder |
| Parametros totales | 5.000 millones (5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine INT4, grupo de 64 (g64) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX (pre-cuantizado INT4, 3,50 GiB) |

## Arquitectura y entrenamiento

El componente principal es un Causal DiT (Diffusion Transformer causal) de 5B parámetros, una arquitectura de difusión basada en transformer utilizada para generación de vídeo. Se acompaña de un encoder VAE de Wan2.2 y un decoder LightVAE de 64 canales, que en conjunto forman el pipeline de codificación y decodificación latente del vídeo generado.

Los pesos están pre-cuantizados en MLX affine INT4 con tamaño de grupo 64, lo que reduce el almacenamiento a 3,50 GiB. No se dispone de información sobre el número de tokens o frames de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El nombre "480p" sugiere una resolución de salida de 480p, aunque no se detalla en la información disponible.

## Capacidades

- Generación de vídeo para *virtual try-on* (probador virtual de ropa).
- Generación condicionada por imagen y prenda, según el contexto de la aplicación LocAvatar.
- Ejecución nativa en Apple Silicon mediante MLX.
- Inferencia cuantizada en INT4 para reducir el uso de memoria.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se ha documentado soporte de visión, audio ni modo de razonamiento explícito más allá del propio pipeline de difusión.

## Casos de uso

- Probador virtual de ropa en macOS: el modelo genera vídeo del usuario con una prenda superpuesta, integrado en la app LocAvatar mediante Swift y MLX.
- Comercio electrónico y moda: generación de vídeos de prueba de prendas para fichas de producto sin sesión de fotos.
- Aplicaciones de escritorio para Apple Silicon: despliegue local en Mac con memoria unificada gracias a la cuantización INT4 de 3,50 GiB.
- Prototipado de experiencias de realidad aumentada: generación de vídeo sintético para previsualización de prendas antes de integrar motores 3D.
- Investigación en generación de vídeo condicionada: uso del Causal DiT de 5B como base para experimentos de difusión de vídeo en hardware Apple.
- Demos y pruebas internas de pipeline VAE + DiT: el paquete incluye encoder Wan2.2 y decoder LightVAE, útil para validar el pipeline completo de latentes a vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos cuantizados ocupan 3,50 GiB; el total del repositorio es de 0,6 GB. La memoria total necesaria para inferencia (incluyendo activaciones y buffers del VAE) no está disponible.
- GPU recomendadas: Apple Silicon (M-series) con MLX; no se especifican modelos concretos.
- Compatibilidad con GPU consumer: diseñado para Apple Silicon; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (framework nativo de Apple) y la app LocAvatar para macOS; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas de la misma categoría (generación de vídeo para virtual try-on en Apple Silicon). No disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se especifica soporte multilingüe (relevante si el pipeline incluye texto).
- No hay benchmarks publicados que permitan evaluar la calidad de generación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.
- La cuantización INT4 puede degradar la calidad de generación frente a pesos en precisión completa.
- Diseñado específicamente para Apple Silicon y MLX; no es portable a otros backends sin conversión.
- Riesgo de alucinación visual (artefactos en la prenda o el cuerpo) no cuantificado.
- No se detalla el tamaño de contexto ni la resolución exacta de salida más allá de la indicación "480p" en el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/wearact-480p-mlx
- Repositorio LocAvatar macOS: https://github.com/locraftapp/locavatar
