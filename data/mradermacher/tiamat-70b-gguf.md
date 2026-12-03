# mradermacher/Tiamat-70B-GGUF

## Resumen

Tiamat-70B-GGUF es la versión cuantizada en formato GGUF del modelo Tiamat-70B, desarrollado originalmente por el usuario c4tdr0ut y cuantizado por mradermacher. Se trata de un modelo de lenguaje de gran tamano (70.553.706.560 parámetros) derivado de la familia Llama 3.3, ajustado mediante SFT con QLoRA y sometido a un proceso de "abliteration" que elimina las capas de rechazo del modelo, dando como resultado un modelo "uncensored" orientado a conversación.

El modelo base parte de la arquitectura transformer densa de Llama 3.3, con licencia llama3.3 y soporte exclusivo para inglés. La versión GGUF facilita su despliegue en entornos de inferencia local mediante llama.cpp, Ollama y herramientas similares, ofreciendo un abanico de cuantizaciones que van desde Q2_K (26,5 GB) hasta Q8_0 (75,1 GB).

Su relevancia actual radica en la posibilidad de ejecutar un modelo de 70B en hardware de consumo mediante cuantización agresiva, aunque con las limitaciones propias de un modelo abliterated y de un ajuste QLoRA ligero. Es un modelo con tracción muy baja (27 descargas, 1 like en el momento de la consulta) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.3) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas); variantes imatrix en repo `-i1-GGUF` |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Tiamat-70B se construye sobre la arquitectura transformer densa de Llama 3.3, con 70.553.706.560 parámetros. El ajuste se realizó mediante SFT (supervised fine-tuning) con QLoRA, un método de bajo rango que permite adaptar modelos grandes con recursos limitados. Posteriormente se aplicó un proceso de abliteration, técnica que identifica y elimina las direcciones de activación responsables de los rechazos, dando lugar a un modelo "uncensored".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La cuantización GGUF la realiza mradermacher con `quantize_version: 2` y `output_tensor_quantised: 1`, ofreciendo tanto cuantizaciones estáticas como ponderadas con imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Razonamiento general y respuesta a instrucciones (derivado del ajuste SFT).
- Generación de código y matemáticas (capacidad heredada de Llama 3.3, no verificada con benchmarks).
- Modo "uncensored": responde sin las capas de rechazo típicas de los modelos alineados.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Generación de texto creativo sin restricciones: el proceso de abliteration permite producir narrativa, guiones o contenido que los modelos alineados rechazarían, útil en entornos de investigación sobre alineación y seguridad.
- Experimentación en investigación sobre abliteration: permite estudiar cómo afecta la eliminación de capas de rechazo a la calidad y coherencia del modelo en comparación con el modelo base.
- Despliegue local en hardware de consumo: con cuantizaciones Q4_K_M (42,6 GB) o Q3_K_M (34,4 GB) puede ejecutarse en GPUs de 48 GB o en configuraciones multi-GPU de consumo mediante llama.cpp.
- Chat conversacional en inglés: adecuado para prototipos de asistentes conversacionales donde se requiera un modelo de 70B con contexto de diálogo.
- Generación de código en pipelines locales: puede integrarse en flujos de trabajo con llama.cpp u Ollama para autocompletado o generación de fragmentos, aunque sin garantías de calidad verificada.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 11 variantes GGUF, lo que permite medir el impacto de la cuantización en la perplejidad y calidad de salida para un modelo de 70B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización):
  - Q2_K: ~26,5 GB
  - Q3_K_M: ~34,4 GB
  - Q4_K_M: ~42,6 GB
  - Q5_K_M: ~50,0 GB
  - Q6_K: ~58,0 GB
  - Q8_0: ~75,1 GB
- GPU recomendadas: A100 80 GB, H100 80 GB para cuantizaciones altas (Q6_K, Q8_0); A100 40 GB o RTX 6000 Ada (48 GB) para Q4_K_M; configuraciones multi-GPU para cuantizaciones bajas en consumer.
- Cabe en consumer GPU: Q2_K y Q3_K_S podrían caber en GPUs de 32 GB (RTX 5090) o en configuraciones multi-GPU de 24 GB (2× RTX 4090) con offloading parcial. Q4_K_M requiere al menos 48 GB de VRAM total.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors: vLLM, TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tiamat-70B-GGUF | 70,5B | no disponible | llama3.3 | GGUF | Abliterated, SFT+QLoRA, solo inglés |
| Llama 3.3 70B Instruct | 70,5B | 128K (según documentación de Meta) | llama3.3 | safetensors, GGUF | Modelo oficial alineado, multilingüe |
| Dolphin 2.9 Llama 3 70B | 70,5B | 8K | llama3 | safetensors, GGUF | Uncensored, SFT, orientado a conversación |

La comparativa se basa en características generales de la familia Llama 3.3; no se dispone de datos de rendimiento específicos de Tiamat-70B para comparar objetivamente.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): puede generar contenido dañino, ofensivo o ilegal sin filtros; no apto para producción orientada al público sin moderación adicional.
- Riesgo elevado de alucinación: el ajuste QLoRA ligero y la abliteration pueden degradar la fidelidad factual; no se han publicado evaluaciones.
- Limitación de idioma: solo inglés; no soporta castellano de forma fiable.
- Longitud de contexto no documentada: no se puede asumir la ventana de 128K de Llama 3.3 sin verificación.
- Licencia llama3.3: impone restricciones de uso comercial (política de uso aceptable de Meta); es necesario revisar los términos antes de cualquier despliegue comercial.
- Tracción muy baja (27 descargas, 1 like): sin validación comunitaria ni informes de calidad independientes.
- Sin benchmarks publicados: no hay evidencia objetiva de rendimiento frente al modelo base.
- El proceso de abliteration puede afectar negativamente a la coherencia y al razonamiento en tareas complejas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tiamat-70B-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Tiamat-70B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Tiamat-70B-i1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Tiamat-70B-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
