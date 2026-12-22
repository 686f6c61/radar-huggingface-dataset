# hamzabouajila/tilawa-v3-lite-c16-l256-int8

## Resumen

`tilawa-v3-lite-c16-l256-int8` es un espejo (mirror) sin modificar del modelo de reconocimiento de voz "listener" de la familia Tilawa v3, en su variante `lite`, cuantizada a int8 y distribuida en formato ONNX. El autor del espejo es el usuario de Hugging Face `hamzabouajila`, pero el modelo original pertenece al proyecto Tilawa (repositorio `yazinsai/tilawa`, paquete `@tilawa/core` 2.2.0). Su propósito es la transcripción de recitación del Corán (tilawa), es decir, reconocimiento de voz en árabe aplicado a grabaciones de recitación coránica.

El modelo se publica como copia byte a byte para permitir que los sistemas de compilación sin acceso a `tilawa.dev` puedan descargarlo. El artefacto pesa 24 869 045 bytes (aproximadamente 24,8 MB) y se distribuye bajo licencia MIT. La arquitectura declarada en las etiquetas es Zipformer, un encoder de reconocimiento de voz basado en conformer con atención lineal y downsampling por etapas, aunque la model card no detalla la configuración interna.

No se han publicado en la información disponible datos sobre número de parámetros, longitud de contexto, idiomas soportados más allá del árabe implícito en la tarea ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (variante `int8` del nombre del modelo) |
| Idiomas soportados | no disponible (tarea orientada a recitación coránica en árabe) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

La única información estructural disponible es que el modelo pertenece a la familia Zipformer, según las etiquetas del repositorio, y que se distribuye como un único archivo ONNX de 24 869 045 bytes. El nombre del artefacto (`c16-l256-int8`) sugiere una configuración concreta de canales y capas junto a cuantización a 8 bits, pero la model card no desglosa el significado de esos identificadores ni la configuración exacta de capas, atención o subsampling.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de ajuste (RLHF, DPO u otras) ni innovaciones técnicas específicas más allá de la propia arquitectura Zipformer y la cuantización int8. El autor del espejo remite a la documentación del proyecto original (`docs/model-card.md` y `NOTICE.md`) para los créditos y avisos sobre los datos de entrenamiento.

## Capacidades

- Reconocimiento automático de voz (ASR) orientado a recitación del Corán (tilawa).
- Transcripción de audio a texto en el dominio específico de la recitación coránica.
- Ejecución en formato ONNX, lo que permite inferencia con runtimes compatibles con ONNX (ONNX Runtime, entre otros).
- Cuantización int8, orientada a reducir el tamaño del artefacto y el coste de cómputo en inferencia.
- No consta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el dominio declarado es la recitación coránica.

## Casos de uso

- Transcripción de recitación coránica para aplicaciones de estudio: el modelo convierte grabaciones de tilawa en texto para generar transcripciones alineadas con el texto coránico, aprovechando su entrenamiento específico en este dominio.
- Verificación de recitación en apps educativas: integrado en una aplicación móvil o web, permite comprobar qué versículos se han recitado y detectar errores u omisiones en la recitación del usuario.
- Indexación y búsqueda de audio coránico: al transcribir grabaciones de recitadores, se pueden construir índices de búsqueda por texto sobre archivos de audio de recitación.
- Generación de subtítulos para vídeos de recitación: el modelo puede producir subtítulos automáticos para contenido audiovisual de recitación coránica, con la ventaja de estar especializado en el vocabulario y la fonética del dominio.
- Despliegue en entornos con recursos limitados: al ser un artefacto ONNX de unos 24,8 MB cuantizado a int8, es adecuado para ejecutarse en dispositivos con poca memoria o en entornos sin GPU, como aplicaciones de escritorio o servidores ligeros.
- Integración en pipelines de compilación sin acceso a red externa: el espejo permite que sistemas de build que no pueden alcanzar `tilawa.dev` descarguen el modelo desde Hugging Face y lo incluyan en sus artefactos de forma reproducible, verificando el hash sha256 publicado.
- Investigación sobre ASR en árabe clásico: como modelo pequeño y de licencia MIT, puede servir como punto de partida o referencia para experimentos de reconocimiento de voz en el dominio de la recitación coránica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto ONNX pesa 24 869 045 bytes (aproximadamente 24,8 MB), por lo que la huella de memoria del modelo es reducida y compatible con CPU.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, el modelo no requiere GPU de gama alta; cualquier GPU con soporte ONNX Runtime sería suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, por tamaño del artefacto (24,8 MB), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); no consta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, que no son runtimes orientados a modelos ASR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente en la documentación proporcionada para establecer una comparativa con alternativas concretas (parámetros, contexto, rendimiento y disponibilidad de modelos ASR comparables no están disponibles).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tilawa-v3-lite-c16-l256-int8 | no disponible | no disponible | no disponible | MIT | ONNX en Hugging Face (espejo) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar especializado en recitación coránica, su rendimiento fuera de ese dominio no está documentado.
- Riesgo de alucinación: no disponible; en ASR el riesgo se traduce en transcripciones incorrectas, pero no hay datos publicados sobre tasas de error.
- Limitaciones de contexto o idioma: no se documentan la longitud máxima de audio procesable ni los idiomas soportados; el dominio declarado es la recitación coránica.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y conservación del aviso de copyright. Los créditos y avisos sobre datos de entrenamiento se remiten a `NOTICE.md` del proyecto original.
- El repositorio es un espejo no oficial: el autor declara no estar afiliado a los autores de Tilawa y recomienda usar el proyecto original para el manifiesto, actualizaciones y soporte.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo de 0.0 GB, lo que sugiere que el artefacto puede no estar completamente subido o indexado; conviene verificar la integridad mediante el sha256 publicado (`532f6195f75e4801ce4f99797de891debc5dc6bde27d9cfc4d9a8ab87409533a`).
- Para producción se recomienda contrastar el artefacto con la fuente original (`tilawa.dev`) y revisar la model card oficial del proyecto Tilawa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hamzabouajila/tilawa-v3-lite-c16-l256-int8
- Fuente original del artefacto: https://tilawa.dev/v3/models/tilawa-v3-lite-c16-l256-int8/1/model.onnx
- Proyecto Tilawa en GitHub: https://github.com/yazinsai/tilawa
- Model card oficial de Tilawa v3: https://github.com/yazinsai/tilawa/blob/main/docs/model-card.md
- Créditos y avisos de datos de entrenamiento: https://github.com/yazinsai/tilawa/blob/main/NOTICE.md
