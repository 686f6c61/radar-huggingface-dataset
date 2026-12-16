# mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-GGUF

## Resumen

MamayLM-Gemma-3-4B-IT-v1.0-GGUF es la version cuantizada en formato GGUF de MamayLM-Gemma-3-4B-IT-v1.0, un modelo de lenguaje instructivo desarrollado por INSAIT-Institute y construido sobre la arquitectura Gemma 3 de Google. La cuantizacion ha sido realizada por mradermacher y publicada en Hugging Face el 28 de septiembre de 2025. El modelo esta disenado principalmente para ucraniano e ingles, con un enfoque en tareas conversacionales y de instrucciones.

Con aproximadamente 3.880 millones de parametros, el modelo se posiciona en la categoria de modelos pequenos pero capaces, adecuado para despliegue en hardware de consumo. La version GGUF facilita su ejecucion en entornos locales mediante herramientas como llama.cpp, Ollama y otros motores compatibles con este formato. La disponibilidad de multiples niveles de cuantizacion (desde Q2_K hasta f16) permite adaptar el modelo a diferentes presupuestos de memoria y requisitos de calidad.

La relevancia de este modelo radica en su especializacion en ucraniano, un idioma con menor representacion en el ecosistema de modelos open source, combinada con la ubicuidad de la arquitectura Gemma 3 y el formato GGUF para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer decoder-only) |
| Parametros totales | 3.880.263.168 (~3,88B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | Ucraniano (uk), ingles (en) |
| Licencia | Gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MamayLM-Gemma-3-4B-IT-v1.0 emplea la arquitectura Gemma 3 de Google, un transformer decoder-only con mecanismos de atencion estandar. Con 3.880 millones de parametros, es un modelo denso (no MoE) optimizado para eficiencia computacional. La version GGUF mantiene la misma arquitectura, unicamente con los pesos cuantizados para reducir el uso de memoria y facilitar la inferencia en CPU y GPU.

Los datos de entrenamiento del modelo base incluyen los conjuntos Goader/kobza, HuggingFaceFW/fineweb-2, HPLT/HPLT2.0_cleaned, wikimedia/wikipedia, HuggingFaceTB/smoltalk2 y open-r1/Mixture-of-Thoughts. Esta combinacion sugiere un entrenamiento que abarca textos web multilingues, datos enciclopedicos, instrucciones conversacionales y datos de razonamiento. El numero total de tokens de entrenamiento y los detalles sobre si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. La cuantizacion GGUF ha sido realizada por mradermacher usando su pipeline de cuantizacion estandar, con version de cuantizacion 2 y cuantizacion de tensores de salida.

## Capacidades

- Generacion de texto en ucraniano e ingles con formato conversacional e instructivo.
- Razonamiento y respuesta a instrucciones complejas, potenciado por el entrenamiento con datos de tipo Mixture-of-Thoughts.
- Capacidad multimodal: el repositorio incluye ficheros mmproj (multi-modal projection) que permiten el procesamiento de imagenes junto con texto, heredada de la arquitectura Gemma 3.
- Soporte de conversaciones multi-turno con rol de sistema, usuario y asistente (formato chat de Gemma 3).
- Generacion de codigo y resolucion de problemas tecnicos en ingles y ucraniano.
- Capacidades de seguimiento de instrucciones orientadas a tareas de asistente.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se dispone de informacion explicita sobre soporte de tool calling o function calling en la documentacion proporcionada.

## Casos de uso

- Atencion al cliente en ucraniano: el modelo puede gestionar conversaciones multi-turno en ucraniano e ingles, siendo adecuado para empresas que atienden a usuarios ucranianohablantes con un modelo ligero desplegable en local.
- Asistente de escritura y traduccion: dado su soporte bilingue ucraniano-ingles, puede emplearse para redaccion de correos, documentos y traduccion asistida entre ambos idiomas en entornos sin conexion a la nube.
- Generacion de codigo en entornos locales: con cuantizacion Q4_K_M (2,6 GB), puede integrarse en IDEs o editores para autocompletado y generacion de codigo en maquinas de desarrollo sin GPU dedicada.
- Procesamiento de documentos con imagenes: gracias a los ficheros mmproj, puede utilizarse para extraer informacion de capturas de pantalla, formularios escaneados o documentos con texto en ucraniano.
- Chatbot educativo en ucraniano: instituciones educativas pueden desplegar el modelo en servidores modestos para ofrecer asistencia en ucraniano sin depender de APIs externas.
- Analisis de texto y resumen: con cuantizaciones de mayor calidad (Q6_K, Q8_0), el modelo puede resumir articulos, noticias o documentos tecnicos en ucraniano e ingles.
- Prototipado rapido de aplicaciones conversacionales: el formato GGUF y la disponibilidad de multiples cuantizaciones permiten probar el modelo en portatiles con 8-16 GB de RAM usando llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K (1,8 GB): ~2-3 GB de VRAM/RAM.
  - Q4_K_M (2,6 GB): ~3-4 GB de VRAM/RAM, recomendado para uso general.
  - Q8_0 (4,2 GB): ~5-6 GB de VRAM/RAM, mejor calidad.
  - f16 (7,9 GB): ~8-9 GB de VRAM/RAM, calidad maxima.
  - mmproj-Q8_0 (0,7 GB) o mmproj-f16 (1,0 GB): memoria adicional para capacidades multimodales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4 (GTX 1650, RTX 3050, RTX 4060). Para Q8_0 o f16 se recomienda RTX 3060 12 GB o superior. En entornos de servidor, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM, y tambien en CPU con 8-16 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, KoboldCpp, y cualquier motor compatible con GGUF. Tambien compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0-GGUF | ~3,88B | No disponible | uk, en | Gemma | Si |
| Gemma 3 4B IT (Google) | ~4B | No disponible | Multiples | Gemma | Si (comunidad) |
| Llama 3.2 3B Instruct | ~3,2B | 128K | Multiples | Llama 3.2 | Si (comunidad) |
| Qwen 2.5 3B Instruct | ~3,1B | 32K | Multiples | Apache 2.0 | Si (comunidad) |

La ventaja diferencial de MamayLM frente a Gemma 3 4B IT es su especializacion en ucraniano mediante datos de entrenamiento adicionales (kobza, HPLT, fineweb-2). Frente a Llama 3.2 3B y Qwen 2.5 3B, MamayLM ofrece mejor cobertura de ucraniano pero menor contexto documentado y una licencia mas restrictiva (Gemma frente a Apache 2.0 en Qwen).

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre datos web (fineweb-2, HPLT, Wikipedia), puede heredar sesgos presentes en dichas fuentes. No se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: como todo modelo de 4B parametros, la probabilidad de generar informacion incorrecta es mayor que en modelos de mayor tamano. No se recomienda su uso en tareas de alta precision sin verificacion humana.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso, incluyendo una politica de uso aceptable y requisitos de atribucion. Es necesario revisar los terminos completos antes de uso comercial.
- Cobertura de idiomas limitada: solo ucraniano e ingles estan oficialmente soportados; el rendimiento en castellano u otros idiomas no esta garantizado.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_S pueden degradar significativamente la calidad de las respuestas; se recomienda Q4_K_M o superior para produccion.
- Modelo cuantizado por tercero: mradermacher es el cuantizador, no el autor original; la calidad de la cuantizacion depende de su pipeline y no ha sido validada por INSAIT-Institute.
- Capacidades multimodales: aunque se incluyen ficheros mmproj, no se documenta el rendimiento real en tareas de vision en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-GGUF
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/MamayLM-Gemma-3-4B-IT-v1.0-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#MamayLM-Gemma-3-4B-IT-v1.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
