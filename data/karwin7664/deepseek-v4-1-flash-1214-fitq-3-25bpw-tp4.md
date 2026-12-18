# karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 es un checkpoint cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario karwin7664 mediante la librería FITQ (Fewest-Instruction Trellis Quantization) 1.0. Se trata de una conversión automática verificada en la factoría EPYC2 FITQ Model Factory, orientada a un presupuesto de hardware concreto: 4 GPU de 64 GiB (256 GiB totales) con caché KV en bf16 y una ventana de contexto objetivo de 128k tokens.

El modelo emplea cuantización trellis a 3.25 bits por peso (bpw), lo que reduce el repositorio a 284,22 GB. La característica diferencial de FITQ 1.0 es que el formato `.fitq` es hardware-neutral: el mismo fichero se ejecuta sin reconversión en CUDA `sm_70` (Volta), `sm_80` (Ampere), `sm_86`, `sm_89` (Ada), `sm_90` (Hopper), `sm_100`/`sm_120` (Blackwell) y Apple Metal.

Es relevante porque demuestra una ruta de despliegue portable para modelos de gran tamaño con contexto largo en clústeres de 4×64 GiB, un perfil muy común en infraestructura on-premise. La licencia heredada del modelo base es MIT. El repositorio no incluye las tablas Engram del modelo original (unos 203 GB en FP8), que deben descargarse por separado desde el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; el repo no detalla la arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 128k (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 trellis, 3.25 bpw; caché KV en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | `.fitq` (FITQ 1.0, hardware-neutral); requiere tablas Engram externas en safetensors FP8 del repo upstream |
| Tamaño del repositorio | 284,22 GB |
| Presupuesto de VRAM | 4× 64 GiB (256 GiB total) |
| Pipeline | image-text-to-text |
| Librería | fitq |
| Verificación de integridad | `fitq verify PASS` (SHA-256 `c66739c8ccd3251b019daf07...`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento. Lo que sí se especifica es el proceso de cuantización: conversión automática a FITQ 1.0 (Fewest-Instruction Trellis Quantization) con un objetivo de 3.25 bits por peso, calibración y captura de activaciones realizadas aplicando las tablas Engram originales sin pérdida, y verificación de integridad mediante `fitq verify`.

Un detalle técnico destacable es la presencia de tablas Engram n-gram en las capas 1 y 14 (`layers.1.engram.embed.weight`, `layers.14.engram.embed.weight`), que el autor excluyó del repositorio (`--table omit`) para evitar subidas duplicadas de unos 203 GB. Estas tablas son shards 47 y 48 del modelo upstream en FP8 y deben descargarse aparte; sin ellas la inferencia no es funcional. La conversión se realizó en EPYC2 (3× Tesla V100 sm_70) con el fork público `wjsghk7664/fitq-Volta`, derivado de `Morrowmake/fitq` (Apache-2.0) y bit-exact respecto a la especificación FITQ 1.0.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text` y tag `conversational`).
- Procesamiento de imagen y texto combinados, según el pipeline declarado.
- Ventana de contexto de 128k tokens, adecuada para documentos largos y conversaciones extensas.
- Ejecución portable entre CUDA (Volta a Blackwell) y Apple Metal sin reconversión.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni modo de razonamiento explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128k tokens, suficiente para mantener el historial completo de una sesión y documentación de producto adjunta.
- Análisis de documentos largos con imágenes: al declarar pipeline `image-text-to-text`, permite resumir o extraer información de informes extensos que incluyan figuras o capturas.
- Despliegue on-premise en clústeres de 4×64 GiB: el presupuesto de VRAM está fijado por diseño, lo que facilita planificar capacidad en infraestructura existente sin recalibrar la cuantización.
- Inferencia en hardware heterogéneo: al ser un formato hardware-neutral, el mismo checkpoint sirve en flotas con mezcla de A100, H100, RTX 40/50 o Apple Metal, simplificando la distribución de artefactos.
- Evaluación de cuantización trellis: investigadores interesados en comparar calidad a 3.25 bpw frente al modelo base en FP8 pueden usar este checkpoint como referencia reproducible (verificación SHA-256 incluida).
- Integración en pipelines de investigación con requisitos de licencia permisiva: la licencia MIT del modelo base facilita su uso en entornos académicos y comerciales sin restricciones copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4× 64 GiB (256 GiB totales) con caché KV en bf16, según el presupuesto de conversión.
- GPU recomendadas: cualquier GPU con soporte CUDA `sm_70` o superior (V100, A100, RTX 30/40/50, H100, Blackwell) o Apple Metal.
- No cabe en GPU de consumo individual: el peso del repositorio es de 284,22 GB y el presupuesto mínimo declarado es de 256 GiB repartidos en 4 GPU.
- Almacenamiento adicional: unos 203 GB extra para las tablas Engram en FP8 del repositorio upstream (shards 47 y 48).
- Opciones de despliegue: runtime FITQ 1.0 (`.fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4 | no disponible | 128k | `.fitq` (3.25 bpw) | MIT | Hugging Face (0 descargas, 0 likes) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | safetensors FP8 | MIT | Hugging Face (upstream) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos cuantizados de la misma categoría.

## Limitaciones y advertencias

- El repositorio no es autocontenido: sin las tablas Engram del modelo upstream (unos 203 GB) la inferencia no funciona.
- No se han publicado métricas de calidad de la cuantización a 3.25 bpw; el impacto en precisión frente al modelo base es desconocido.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia comunitaria de uso en producción.
- La licencia MIT se hereda del modelo base, pero conviene verificar los términos completos en el fichero `LICENSE` del repositorio.
- El formato `.fitq` requiere un runtime específico (FITQ 1.0); no es compatible directamente con ecosistemas estándar como llama.cpp o vLLM según la información disponible.
- La conversión se realizó con un fork comunitario (`wjsghk7664/fitq-Volta`) sobre hardware Volta; aunque se declara bit-exact respecto a la especificación, no hay validación independiente publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Fichero de verificación: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/karwin7664/DeepSeek-V4.1-Flash-1214-FITQ-3.25bpw-tp4/blob/main/LICENSE
