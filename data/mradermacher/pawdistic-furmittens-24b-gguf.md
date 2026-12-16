# mradermacher/Pawdistic-FurMittens-24B-GGUF

## Resumen

Pawdistic-FurMittens-24B-GGUF es la version cuantizada en formato GGUF del modelo base Pawdistic-FurMittens-24B, un modelo de lenguaje de 23.572.403.200 parametros (aproximadamente 23,6B) orientado a generacion conversacional y roleplay en ingles. La cuantizacion ha sido realizada por mradermacher, un autor conocido en el ecosistema de Hugging Face por producir versiones GGUF de modelos open source para su uso con llama.cpp y herramientas compatibles.

El modelo base esta etiquetado por su autor como "nsfw", "explicit", "roleplay", "unaligned" y "dangerous", lo que indica que ha sido ajustado deliberadamente para reducir o eliminar los mecanismos de alineamiento y seguridad tipicos de los modelos comerciales. Esta orientacion lo hace relevante para comunidades de roleplay creativo sin restricciones, pero tambien conlleva riesgos importantes de uso en produccion y restricciones legales derivadas de su licencia Mistral Research License (MRL).

La relevancia actual del modelo radica en la disponibilidad de cuantizaciones GGUF de alta calidad (desde Q2_K hasta Q8_0) que permiten ejecutar un modelo de 23,6B parametros en hardware de consumo, algo impensable en precision completa. El modelo fue creado el 30 de marzo de 2025 y actualizado el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, detalles no especificados) |
| Parametros totales | 23.572.403.200 (~23,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License 0.1) |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors presumiblemente |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base Pawdistic-FurMittens-24B en la documentacion proporcionada. El numero de parametros (23,6B) y el hecho de que el autor de la cuantizacion lo convierta desde un modelo base con `convert_type: hf` sugiere una arquitectura transformer estandar, pero no se especifica si emplea atencion completa, sliding window, atencion lineal u otras variantes. Tampoco se indica si es un modelo denso o MoE.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado. Las etiquetas "unaligned" y "dangerous" sugieren que el ajuste final se realizo con tecnicas de abliteration o fine-tuning sin refuerzo de seguridad, pero esto es una inferencia a partir de las etiquetas y no un dato confirmado en la documentacion. La cuantizacion GGUF fue generada con `quantize_version: 2` y `output_tensor_quantised: 1`, lo que indica un proceso de cuantizacion estandar de llama.cpp con tensores cuantizados.

## Capacidades

- Generacion de texto en ingles con foco en conversacion y roleplay.
- Modo conversacional multi-turno orientado a personajes y escenarios de ficcion.
- Contenido explicito y NSFW permitido por diseno (etiquetas "nsfw" y "explicit").
- Comportamiento "unaligned": menor probabilidad de rechazos por politicas de seguridad.
- Capacidad de razonamiento y generacion de codigo: no documentada especificamente, pero plausible dado el tamano del modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Roleplay conversacional sin restricciones: el modelo esta ajustado especificamente para mantener personajes y narrativas en ingles sin los rechazos tipicos de modelos alineados, lo que lo hace adecuado para comunidades de ficcion interactiva y juegos de rol por texto.
- Generacion de ficcion explicita: la etiqueta "nsfw" y el ajuste "unaligned" permiten generar narrativa adulta sin las trabas de filtros de seguridad, util para autores de contenido para adultos que necesitan asistencia en borradores.
- Simulacion de personajes en proyectos de entretenimiento: puede integrarse en aplicaciones de chat con personajes personalizados donde se requiera coherencia de voz y ausencia de moralizacion.
- Investigacion sobre alineamiento y seguridad: al ser un modelo deliberadamente "unaligned", sirve como caso de estudio para investigadores que analizan diferencias de comportamiento entre modelos alineados y no alineados.
- Evaluacion de cuantizaciones GGUF: la disponibilidad de 11 variantes de cuantizacion (Q2_K a Q8_0) permite estudiar el trade-off entre tamano, velocidad y calidad en un modelo de 23,6B, util para benchmarking de infraestructura de inferencia local.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (14,4 GB) o Q5_K_M (16,9 GB), el modelo puede ejecutarse en GPUs consumer de gama alta (RTX 4090 con 24 GB) o en configuraciones con RAM del sistema, para usuarios que priorizan privacidad y control total sobre el contenido generado.
- Prototipado de chatbots de nicho: para desarrolladores que necesitan un modelo conversacional en ingles sin restricciones de contenido en entornos controlados y con fines de investigacion o entretenimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluyendo overhead de contexto):
  - Q2_K (9,0 GB): ~10-11 GB de VRAM.
  - Q3_K_M (11,6 GB): ~12-13 GB de VRAM.
  - Q4_K_M (14,4 GB): ~15-16 GB de VRAM.
  - Q5_K_M (16,9 GB): ~18-19 GB de VRAM.
  - Q6_K (19,4 GB): ~20-21 GB de VRAM.
  - Q8_0 (25,2 GB): ~26-27 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q6_K; A100 40GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) equivalente a la 4090 en VRAM.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones hasta Q6_K; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) con Q4_K_S o Q4_K_M ajustando contexto; en GPUs de 12 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui (oobabooga), koboldcpp; compatible con endpoints (tag `endpoints_compatible`). No se indica soporte para vLLM o TGI en formato GGUF (estos suelen requerir safetensors).
- Latencia y throughput estimados: no disponibles. Dependen de la GPU, la cuantizacion y la longitud de contexto; en RTX 4090 con Q4_K_M se espera un throughput de decenas de tokens por segundo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Pawdistic-FurMittens-24B-GGUF | 23,6B | no disponible | MRL (research) | GGUF | NSFW, unaligned, roleplay, solo ingles |
| Mistral Small 24B (referencia de tamano) | ~24B | 32K (tipico) | Apache 2.0 (segun version) | safetensors, GGUF | Alineado, multilingue, uso comercial permitido |
| Yi-34B (referencia de tamano cercano) | 34B | 4K-200K segun variante | Apache 2.0 / Yi License | safetensors, GGUF | Alineado, multilingue |
| Dolphin 2.9 Llama 3 70B (referencia unaligned) | 70B | 8K-128K | Llama 3 License | safetensors, GGUF | Unaligned, roleplay, mayor tamano |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo para comparar en benchmarks. La principal diferencia frente a alternativas alineadas es su orientacion NSFW y unaligned, y frente a otros modelos unaligned de mayor tamano (como Dolphin), su menor huella de memoria permite ejecucion en GPU consumer.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo "unaligned" y orientado a roleplay NSFW, es probable que reproduzca sesgos de genero, violencia y contenido sexual sin filtros; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado; modelos de 23,6B sin benchmarks publicados tienen riesgo desconocido, especialmente en tareas factuales.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: la licencia MRL (Mistral Research License 0.1) restringe el uso comercial; es necesario revisar el texto completo en https://mistral.ai/licenses/MRL-0.1.md antes de cualquier despliegue productivo. El uso comercial no esta permitido sin autorizacion expresa.
- Caveats para produccion: el modelo esta etiquetado como "dangerous" y "not-for-all-audiences"; no es apto para aplicaciones orientadas al publico general, atencion al cliente ni entornos donde se requieran garantias de contenido seguro. La ausencia de alineamiento implica que puede generar contenido ilegal o danino si se le induce, lo que traslada toda la responsabilidad al operador.
- La cuantizacion GGUF introduce perdida de calidad respecto al modelo base en safetensors; las variantes Q2_K y Q3_K_S tienen calidad notablemente inferior (la propia model card marca Q3_K_M como "lower quality").
- No hay informacion sobre el proceso de entrenamiento del modelo base, lo que dificulta evaluar su procedencia de datos y posibles problemas de contaminacion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/Pawdistic-FurMittens-24B-GGUF
- Modelo base: https://huggingface.co/Mawdistical/Pawdistic-FurMittens-24B
- Cuantizaciones con imatrix (i1): https://huggingface.co/mradermacher/Pawdistic-FurMittens-24B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Pawdistic-FurMittens-24B-GGUF
- Licencia MRL 0.1: https://mistral.ai/licenses/MRL-0.1.md
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
