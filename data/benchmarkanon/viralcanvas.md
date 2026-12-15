# benchmarkanon/ViralCanvas

## Resumen

ViralCanvas es un modelo de difusión sequence-to-image desarrollado por el usuario benchmarkanon que convierte una secuencia de nucleótidos en una representación RGB aprendida, pensada para evaluación downstream dentro de un benchmark biológico. Se construye sobre dos modelos base: el codificador congelado LucaVirus-mask-step3.8M (LucaGroup) y el backbone generativo Stable Diffusion 3.5 Medium (Stability AI), combinados mediante adaptadores de condición y estilo entrenados por el proyecto.

El repositorio distribuye tres etapas serializadas: un codificador de secuencia congelado en formato SafeTensors (etapa S1, checkpoint del paper 37.746), un generador auto-supervisado con tensores de condicionamiento espacial (etapa S2, checkpoint 3.673) y un generador semánticamente fundamentado (etapa S3, checkpoint 16.800). La generación final emplea 20 pasos de FlowMatchEulerDiscreteScheduler, CFG 1.0, condicionamiento de texto vacío y salida de 512×512 píxeles.

Su relevancia es metodológica más que de producto: propone un pipeline reproducible para visualizar secuencias virales como imágenes evaluables, con pesos, hashes, revisiones fijadas de los modelos base y un benchmark emparejado (ViralVis-Bench) que permite comparar representaciones. El autor advierte explícitamente de que los colores y texturas generados no tienen un significado biológico universal establecido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (backbone SD 3.5 Medium) con codificador de secuencia congelado (LucaVirus) y adaptadores de condición y estilo |
| Parámetros totales | No disponible (el repo ocupa 5,3 GB; los checkpoints se identifican por paso: 37.746 en S1, 3.673 en S2, 16.800 en S3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrada: secuencia de nucleótidos; condicionamiento de texto vacío) |
| Licencia | No disponible en los metadatos de Hugging Face; la model card indica MIT para los pesos upstream de LucaVirus, Stability AI Community License para los pesos de imagen y MIT para el código del repositorio GitHub |
| Formato de pesos | SafeTensors (`encoder.safetensors`, `generator.safetensors`), más `config.json`, `checkpoints.json` y `checksums.json` |

## Arquitectura y entrenamiento

ViralCanvas combina un codificador de secuencia congelado (LucaVirus-mask-step3.8M, revisión `9393e4311e630667a2523779677611246a2e427e`) con el backbone de difusión Stable Diffusion 3.5 Medium (revisión `b940f670f0eda2d07fbb75229e779da1ad11eb80`). El codificador S1 se exporta sin el prefijo `lucavirus.`, sin la cabeza de predicción enmascarada, sin estado del optimizador y sin el corpus de entrenamiento. Sobre ese codificador se entrenan dos generadores: S2, auto-supervisado, y S3, semánticamente fundamentado, cada uno acompañado de tensores de condicionamiento espacial.

La inferencia final usa adaptadores de condición y estilo entrenados por el proyecto, 20 pasos de FlowMatchEulerDiscreteScheduler, CFG 1.0, condicionamiento de texto vacío y resolución de salida 512×512. Las imágenes del benchmark compartido se generan con semilla 101. El renderer suministrado acepta tensores de condicionamiento específicos de cada etapa; no implementa el preprocesado de secuencia en bruto ni acepta el archivo de pesos S1 como tensor de condicionamiento. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de secuencias de nucleótidos mediante difusión (sequence-to-image).
- Representación RGB aprendida de secuencias virales para evaluación downstream.
- Condicionamiento espacial por etapa (S2 auto-supervisado y S3 semánticamente fundamentado).
- Renderizado determinista con semilla fija (semilla 101 en el benchmark compartido).
- Integración con el benchmark emparejado ViralVis-Bench para comparación de representaciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo thinking, visión de entrada, audio ni otras modalidades distintas de la secuencia de entrada y la imagen de salida.

## Casos de uso

- Evaluación de representaciones de secuencias virales: usar las imágenes generadas por S1, S2 y S3 como entrada de modelos de visión downstream y comparar su rendimiento sobre ViralVis-Bench, aprovechando que el benchmark empareja cada secuencia con su imagen y sus digests de referencia.
- Reproducción de experimentos del paper: cargar el backbone SD 3.5 Medium fijado por revisión y el `generator.safetensors` de la etapa deseada, y regenerar las imágenes con semilla 101 para verificar resultados frente a los hashes incluidos en `checksums.json`.
- Auditoría de procedencia de pesos: emplear `checkpoints.json`, `checksums.json` y las revisiones fijadas de LucaVirus y SD 3.5 Medium para verificar que los tensores corresponden al checkpoint del paper (paso 37.746 en S1) antes de integrarlos en un pipeline de investigación.
- Estudio comparativo de condicionamiento auto-supervisado frente a semánticamente fundamentado: ejecutar S2 y S3 sobre el mismo control de laboratorio (fago MS2 incluido en `example/`) y medir diferencias en las imágenes resultantes para analizar el efecto del condicionamiento semántico.
- Docencia y divulgación de bioinformática visual: ilustrar cómo un codificador de secuencias puede proyectarse a un espacio de imagen aprendido, usando el control MS2 y sus PNG de referencia como ejemplo reproducible.
- Integración en pipelines de investigación con adaptadores: reutilizar los adaptadores de condición y estilo del proyecto sobre el backbone SD 3.5 Medium para generar representaciones de nuevas secuencias una vez preprocesadas externamente, ya que el renderer no acepta secuencia en bruto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el dataset `benchmarkanon/ViralVis-Bench` como benchmark emparejado, pero no se incluyen métricas numéricas en la model card ni en los metadatos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 5,3 GB y el backbone SD 3.5 Medium se carga aparte, por lo que el requisito real depende del backbone y de la precisión empleada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: renderer propio del proyecto sobre el backbone SD 3.5 Medium fijado por revisión; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput estimados: no disponible; se conocen 20 pasos de FlowMatchEulerDiscreteScheduler, CFG 1.0 y salida 512×512, pero sin tiempos medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de sequence-to-image para biología ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Los colores y texturas generados no tienen un significado biológico universal establecido; las imágenes deben interpretarse únicamente a través del benchmark acompañante.
- El renderer suministrado no implementa el preprocesado de secuencia en bruto ni acepta el archivo de pesos S1 como tensor de condicionamiento, lo que limita su uso directo sobre secuencias nuevas.
- La licencia del repositorio no está declarada en los metadatos de Hugging Face; los pesos dependen de los términos de LucaVirus (MIT) y de la Stability AI Community License, con condiciones de acceso propias del backbone SD 3.5 Medium.
- El modelo base SD 3.5 Medium debe obtenerse del publicador sujeto a sus condiciones de acceso y términos, lo que puede restringir la redistribución y el uso comercial.
- No se documentan sesgos, riesgos de alucinación, idiomas soportados ni límites de contexto; al no haber condicionamiento de texto, no aplican capacidades lingüísticas.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, por lo que no hay evidencia comunitaria de uso en producción.
- El autor no publica métricas de benchmarks en la información disponible, lo que impide validar el rendimiento de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benchmarkanon/ViralCanvas
- Código del proyecto: https://github.com/changcv2021/ViralCanvas
- Dataset benchmark emparejado: https://huggingface.co/datasets/benchmarkanon/ViralVis-Bench
- Modelo base LucaVirus: https://huggingface.co/LucaGroup/LucaVirus-mask-step3.8M
- Modelo base Stable Diffusion 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Model card upstream de LucaVirus: https://huggingface.co/LucaGroup/LucaVirus-mask-step3.8M/blob/9393e4311e630667a2523779677611246a2e427e/README.md
- Codificador S1: https://huggingface.co/benchmarkanon/ViralCanvas/blob/main/s1/encoder.safetensors
- Configuración S1: https://huggingface.co/benchmarkanon/ViralCanvas/blob/main/s1/config.json
- Directorio S1: https://huggingface.co/benchmarkanon/ViralCanvas/tree/main/s1
