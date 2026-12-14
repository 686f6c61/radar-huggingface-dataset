# lylybig8/Marco-Nano-hau-100k-top8-lora-r64

## Resumen

Marco-Nano-hau-100k-top8-lora-r64 es un checkpoint de entrenamiento publicado por el usuario lylybig8 en Hugging Face. Se trata de un adaptador LoRA (rango 64) entrenado sobre el modelo base lylybig8/Marco-Nano-Base, según los metadatos del repositorio. El nombre sugiere una configuración de mezcla de expertos con top-8 (top8) y un conjunto de datos de aproximadamente 100.000 muestras (100k), aunque la model card no detalla estas características de forma explícita.

El repositorio tiene un tamaño de 0,7 GB y contiene, según la model card, "todos los archivos auditados del directorio del modelo fuente, incluidos los pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador". Es, por tanto, un artefacto de tipo training-checkpoint más que un modelo listo para producción: no incluye pipeline declarado, licencia ni idiomas especificados en los metadatos.

La relevancia de esta ficha es limitada: se trata de un checkpoint de bajo perfil (0 descargas, 0 likes, creado en diciembre de 2026) sin documentación técnica sustantiva. No debe confundirse con un modelo base publicable; su interés es fundamentalmente arqueológico o de reproducibilidad de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (según tags; detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-8 según el nombre, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (según tag; lista concreta no disponible) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un adaptador LoRA de rango 64 sobre el modelo base lylybig8/Marco-Nano-Base. Los tags del repositorio incluyen "mixture-of-experts" y "multilingual", lo que sugiere que el modelo base emplea una arquitectura MoE con enrutamiento top-8, aunque no se especifican el número total de parámetros, el número de expertos, la dimensión oculta ni la longitud de contexto.

El repositorio contiene pesos finales, checkpoints intermedios retenidos y estados de optimizador/entrenador, según la model card. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card advierte que los directorios de checkpoint sin archivos de pesos "se conservan tal como se encontraron y no debe asumirse que sean reanudables". Tampoco se detalla ninguna innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto: capacidad esperable por herencia del modelo base, sin confirmación documental.
- Razonamiento y código: no disponible.
- Matemáticas: no disponible.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el tag "multilingual" sugiere soporte de varios idiomas, pero no se enumeran.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Reproducibilidad de entrenamiento: el repositorio conserva estados de optimizador y checkpoints intermedios, lo que permite auditar o reanudar parcialmente un entrenamiento LoRA sobre Marco-Nano-Base.
- Investigación sobre adaptadores LoRA de rango 64: útil para estudiar el efecto del rango en tareas multilingües sobre un modelo MoE.
- Experimentación con mezcla de expertos: permite comparar el comportamiento del adaptador frente al modelo base sin adaptar.
- Fine-tuning posterior: puede servir como punto de partida para ajustes adicionales sobre Marco-Nano-Base.
- Auditoría de artefactos de entrenamiento: el manifiesto UPLOAD_MANIFEST.json facilita la trazabilidad de archivos fuente.
- Docencia y análisis de repositorios de checkpoints: ejemplo de estructura de publicación de estados de entrenador y pesos finales.

No se recomienda su uso en producción sin validación previa, dado que no hay pipeline, licencia ni benchmarks declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base, no documentado).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA, requeriría cargarse junto con el modelo base mediante bibliotecas compatibles (por ejemplo, PEFT), aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada, y el modelo base Marco-Nano-Base carece de documentación pública suficiente para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribución.
- Idiomas no enumerados: el tag "multilingual" no concreta qué lenguas cubre.
- Sin benchmarks ni evaluación publicada: imposible estimar calidad o regresiones frente al modelo base.
- Checkpoints posiblemente no reanudables: la propia model card advierte que los directorios sin pesos no deben asumirse reanudables.
- Riesgo de alucinación: no evaluado.
- Sesgos conocidos: no documentados.
- Estado del repositorio: 0 descargas y 0 likes, sin señales de validación por la comunidad.
- Fecha de creación futura (2026-12-14): metadato atípico que conviene verificar antes de confiar en el artefacto.
- No es un modelo autónomo: requiere el modelo base lylybig8/Marco-Nano-Base para funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lylybig8/Marco-Nano-hau-100k-top8-lora-r64
- Modelo base: https://huggingface.co/lylybig8/Marco-Nano-Base
- Índice completo del repositorio: https://huggingface.co/lylybig8/Multilingual-MoE-historical-files
