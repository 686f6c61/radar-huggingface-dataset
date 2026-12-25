# mradermacher/ReWiz-7B-GGUF

## Resumen
ReWiz-7B-GGUF es la colección de cuantizaciones en formato GGUF del modelo theprint/ReWiz-7B, publicada por el usuario mradermacher el 17 de octubre de 2024. Se trata de un modelo de lenguaje de 7.248.023.552 parámetros (aproximadamente 7,25 mil millones) orientado a la generación de texto conversacional, derivado de la familia Mistral y ajustado mediante SFT. El repositorio incluye versiones desde Q2_K hasta f16, lo que permite ejecutarlo en hardware muy variado con llama.cpp, Ollama u otros motores compatibles con GGUF.

El modelo base theprint/ReWiz-7B fue entrenado sobre conjuntos de datos como KingNish/reasoning-base-20k, arcee-ai/EvolKit-20k y cognitivecomputations/WizardLM_alpaca_evol_instruct_70k_unfiltered, lo que sugiere un enfoque en razonamiento e instrucciones. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. El repositorio acumula 469 descargas y no tiene likes registrados; el pipeline no está especificado en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral, según tags del repo) |
| Parámetros totales | 7.248.023.552 (aprox. 7,25B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (y variantes imatrix en el repo i1-GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas del modelo base) |

## Arquitectura y entrenamiento
El modelo base theprint/ReWiz-7B sigue una arquitectura Transformer de tipo Mistral, con 7.248.023.552 parámetros totales. El proceso de entrenamiento combina SFT (según los tags `trl` y `sft`) sobre tres conjuntos de datos: KingNish/reasoning-base-20k (razonamiento), arcee-ai/EvolKit-20k e cognitivecomputations/WizardLM_alpaca_evol_instruct_70k_unfiltered. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

Las cuantizaciones GGUF publicadas por mradermacher emplean el formato estándar de llama.cpp, con conversión desde pesos Hugging Face (convert_type: hf) y vocabulario del modelo original. Existe una variante adicional con cuantización imatrix (ReWiz-7B-i1-GGUF) que ofrece mayor fidelidad para algunos tamaños. No se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades
- Generación de texto conversacional en inglés, orientada a instrucciones.
- Razonamiento y resolución de problemas, dado el uso de datasets específicos de razonamiento (reasoning-base-20k).
- Capacidad de seguimiento de instrucciones complejas gracias al ajuste con datos tipo EvolKit y WizardLM.
- Uso compatible con tool calling y function calling no está documentado explícitamente en la información disponible; el repo incluye el tag `text-generation-inference`, lo que sugiere compatibilidad con endpoints de inferencia estándar de Hugging Face.
- Capacidades multilingües: no documentadas; el modelo está etiquetado únicamente en inglés (`en`), por lo que el rendimiento en castellano no puede garantizarse.
- No se documenta modo de razonamiento explícito con etiquetas think, ni capacidades de visión, audio u otras modalidades.

## Casos de uso
- Generación de código y asistencia técnica en inglés: el modelo puede utilizarse en editores y entornos de desarrollo para autocompletar y responder preguntas técnicas, aprovechando su entrenamiento sobre instrucciones de programación.
- Razonamiento asistido en pipelines de análisis: al estar ajustado con datos de razonamiento (reasoning-base-20k), puede emplearse en tareas de descomposición de problemas y generación de justificaciones paso a paso en inglés.
- Chatbot conversacional en inglés sobre endpoints: la combinación de tags `text-generation-inference` y `endpoints_compatible` permite desplegarlo directamente en Hugging Face Endpoints o en infraestructura propia con TGI.
- Pruebas de concepto locales en portátiles o estaciones de trabajo: al estar disponibles cuantizaciones desde 2,8 GB (Q2_K), el modelo cabe en GPUs de consumo y puede ejecutarse con Ollama o llama.cpp para prototipos de asistentes personales.
- Evaluación de modelos de razonamiento: investigadores pueden usar las distintas cuantizaciones para medir el impacto de la compresión en tareas de instrucción y razonamiento, comparando Q4_K_M frente a Q8_0.
- Integración en aplicaciones offline o edge en inglés: con cuantizaciones Q4/Q5 y formato GGUF, puede embeberse en aplicaciones de escritorio o servidores locales sin acceso a Internet, siempre que el dominio de la tarea esté en inglés.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3 a 4 GB con Q2_K (2,8 GB de pesos) hasta alcanzar unos 8-9 GB con Q8_0 (7,8 GB de pesos) o 16 GB con f16 (14,6 GB de pesos), incluyendo overhead de contexto.
- GPU recomendadas: A100, H100 o L40S para despliegues en producción con f16 o Q8_0; RTX 4090/4080/3090 para Q4_K_M y Q5_K_M con holgura.
- Cabe en GPUs de consumo: sí, por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso tarjetas de 6-8 GB con cuantizaciones Q3_K_M/Q4_K_S (3,6-4,5 GB de pesos).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (TGI) según los tags del repo, y servidores compatibles con GGUF. vLLM no se menciona en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReWiz-7B-GGUF (este modelo) | 7,25B | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF (mradermacher); base en theprint/ReWiz-7B |
| Mistral-7B-Instruct-v0.2 | ~7,24B | 32K (según ficha oficial) | benchmarks públicos en model card | Apache 2.0 | amplia disponibilidad |
| Llama-2-7B-Chat | ~6,74B | 4K | benchmarks públicos | Llama 2 Community License | amplia disponibilidad |
| Zephyr-7B-Beta | ~7,24B | 32K | benchmarks públicos (MT-Bench) | MIT | amplia disponibilidad |

La comparativa con Mistral-7B-Instruct y Zephyr-7B-Beta se basa en que comparten tamaño y familia; los datos concretos de rendimiento de ReWiz-7B no están disponibles, por lo que no se puede afirmar una posición relativa sin publicaciones de benchmarks. La ventaja principal de este repo es la disponibilidad de cuantizaciones GGUF listas para usar en llama.cpp.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan análisis de sesgos en la información disponible; el entrenamiento con datos no filtrados (WizardLM_alpaca_evol_instruct_70k_unfiltered) puede ampliar sesgos y contenido problemático.
- Riesgo de alucinación: propio de modelos de 7B; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de idioma: el modelo está orientado exclusivamente a inglés; el rendimiento en castellano u otros idiomas no está garantizado y previsiblemente será inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales significativas, pero se recomienda revisar los términos del modelo base theprint/ReWiz-7B por si hubiera cláusulas distintas.
- Caveats para producción: las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad; para producción se recomienda Q4_K_M o superior. No se especifica la longitud de contexto efectiva, lo que obliga a validarla empíricamente antes de desplegar conversaciones largas.
- No se documentan mecanismos de seguridad, filtros ni alineación reforzada (RLHF/DPO) en la información disponible.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/ReWiz-7B-GGUF
- Repo de cuantizaciones imatrix: https://huggingface.co/mradermacher/ReWiz-7B-i1-GGUF
- Página de descarga con overview: https://hf.tst.eu/model#ReWiz-7B-GGUF
- Modelo base: https://huggingface.co/theprint/ReWiz-7B
- Datasets usados: https://huggingface.co/datasets/KingNish/reasoning-base-20k, https://huggingface.co/datasets/arcee-ai/EvolKit-20k, https://huggingface.co/datasets/cognitivecomputations/WizardLM_alpaca_evol_instruct_70k_unfiltered
- Solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
