# mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo i1 (quants ponderados con fichero imatrix), del modelo senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated. El autor de la cuantizacion es mradermacher, un empaquetador conocido de pesos en GGUF para el ecosistema llama.cpp. El modelo original deriva de Qwen2.5-0.5B-Instruct de Alibaba, un transformer decoder-only denso de 0,494.032.768 parametros (aproximadamente 0,5 B), sobre el que se ha aplicado una tecnica de "abliteration" para eliminar direcciones de rechazo en el espacio de activaciones.

El interes de esta ficha es practico: permite ejecutar un modelo conversacional de 0,5 B en CPU, en portatiles sin GPU o en dispositivos de borde, con una huella que va desde 0,4 GB en cuantizaciones de 1 a 2 bits hasta aproximadamente 0,6-0,7 GB en cuantizaciones de 6 a 8 bits, todo dentro de un repository de 8,6 GB que incluye la matriz completa de variantes. La licencia Apache 2.0 y el formato GGUF lo hacen directamente desplegable con llama.cpp, Ollama o servidores compatibles con la API de OpenAI.

La relevancia actual del modelo es acotada pero clara: sirve como base para prototipos de chat sin filtros, pruebas de robustez frente a cuantizacion agresiva en modelos muy pequenos y experimentos academicos sobre abliteration. No es un modelo para tareas de razonamiento complejo ni para produccion con requisitos de fiabilidad alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2), sin mezcla de expertos |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la configuracion de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_XS, i1-Q2_K, i1-IQ3_M, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_1 y otras variantes Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_M, IQ4_XS, Q2_K_S, Q3_K_S, Q3_K_L, IQ1_M, IQ1_S, Q4_0, Q4_1, IQ3_S, IQ3_XS; ademas de fichero imatrix para generar cuantizaciones propias |
| Idiomas soportados | en (segun metadatos del Hub y de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base se distribuye en safetensors y bf16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con atencion de causalidad estandar, normalizacion RMSNorm y capas feed-forward con activacion SwiGLU. Tiene 494.032.768 parametros y esta disenado para ser ejecutado en entornos con memoria muy limitada. El modelo base se distribuye en bf16 y safetensors; esta ficha corresponde a la version cuantizada en GGUF con el metodo i1 de mradermacher, que emplea un fichero imatrix (matriz de importancia) para ponderar los tensores durante la cuantizacion.

Sobre el modelo Instruct original se ha aplicado una ablitation de "senbonzakura": un procedimiento que identifica y elimina las direcciones de activacion responsables de los rechazos, de modo que el modelo deja de negarse a responder a peticiones que el modelo alineado rechazaria. La model card de esta ficha es una plantilla auto-generada de mradermacher, no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la fase original. Tampoco documenta la metodologia exacta de la abliteration ni sus hiperparametros. Los metadatos indican que la cuantizacion se ha generado con quantize_version 2 y output_tensor_quantised 1, con conversion de tipo hf, para el prefijo de vocabulario y el conjunto de tags nieboulders/nicoboss.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a un unico turno y a dialogos cortos.
- Respuestas menos restringidas que el modelo Instruct original gracias a la abliteration, con menor tendencia a rechazar peticiones.
- Razonamiento basico y resolucion de problemas sencillos, limitado por el tamano de 0,5 B.
- Generacion de codigo y completado de fragmentos cortos, sin garantia de correccion en tareas complejas.
- Capacidad multilingue nominal ausente: los metadatos solo declaran "en".
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking mode).
- No se documenta soporte de agentes, vision, audio ni modalidades adicionales.
- Compatible con endpoints que aceptan GGUF y con las plantillas de chat de Qwen2.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el modelo se carga en llama.cpp o Ollama en cuestion de segundos y permite iterar sobre prompts y plantillas de chat sin dependencias de red ni GPU.
- Ejecucion en dispositivos de borde y portatiles sin GPU: con cuantizaciones i1-Q4_0 o i1-IQ4_XS (0,4-0,5 GB) cabe en CPU con unas pocas decenas de MB de RAM extra para el contexto, util para asistentes embebidos.
- Experimentacion academica sobre abliteration y seguridad: permite replicar estudios sobre eliminacion de direcciones de rechazo y medir el equilibrio entre utilidad y seguridad en modelos muy pequenos.
- Generacion de texto de relleno y resumenes cortos en pipelines de bajo coste: adecuado para tareas donde no se requiere alta precision y si un modelo con latencia minima y consumo de memoria trivial.
- Filtrado y clasificacion de texto breve: con prompts bien disenados, el modelo puede etiquetar mensajes o clasificar intenciones dentro de una ventana corta, a coste practicamente nulo.
- Base para desarrollo de tecnicas de cuantizacion: el fichero imatrix y la matriz completa de variantes i1 IQ1 a Q6 hacen de este modelo un banco de pruebas para comparar calidad frente a tamanio en modelos de menos de 1 B de parametros.
- Chat de soporte sin restricciones en entornos de investigacion controlados: el modelo evita negativas, lo que resulta util en estudios que necesitan medir el comportamiento del modelo base frente a peticiones de doble uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta ficha no incluye metricas comparativas (MMLU, HumanEval, GSM8K u otras), y el author de la cuantizacion no proporciona datos de evaluacion asociados a las cuantizaciones i1.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,4 GB en cuantizaciones i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M y i1-Q2_K_S, y aproximadamente 0,7-0,8 GB en Q6_K. Los typos de cuantizacion i1-Q4_0 e i1-IQ4_XS ocupan 0,4-0,5 GB. El fichero imatrix ocupa 0,1 GB y solo se usa para generar cuantizaciones propias.
- GPU recomendadas: no se requieren; con 0,5 B de parametros el modelo cabe en cualquier GPU de gama baja (GTX 1650, RTX 3050, RTX 4090 sobrada). Un A100 o H100 solo tiene sentido si se quiere maximizar throughput en batching.
- Cabe en cualquier GPU consumidora: incluso las integradas (Intel iGPU, Apple Silicon) ejecutan el modelo con llama.cpp en RAM compartida.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con la API de OpenAI basados en llama.cpp, y TGI si se recurre a la conversion previa a safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia practica, un modelo de 0,5 B en CPU moderna suele generar decenas de tokens por segundo en Q4, pero no se proporciona medicion verificada para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF (este) | 494 M | No disponible | Apache 2.0 | GGUF en HF, autor mradermacher | Version sin rechazos, cuantizada con imatrix |
| Qwen2.5-0.5B-Instruct (Alibaba, original) | 494 M | No disponible en esta ficha | Apache 2.0 | HF oficial, safetensors | Version alineada con rechazos; punto de partida |
| Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated (sin cuantizar) | 494 M | No disponible | Apache 2.0 | HF, safetensors | Modelo base de esta ficha; requiere transformers |
| SmolLM2-360M-Instruct (HuggingFace) | Aprox. 360 M | No disponible en esta ficha | Apache 2.0 | HF, safetensors y GGUF | Alternativa muy pequena, sin abliteration conocida |

## Limitaciones y advertencias

- El modelo es una abliferacion: elimina total o parcialmente los mecanismos de rechazo del modelo Instruct original, por lo que puede responder a peticiones que el modelo alineado rechazaria. Uso responsable y bajo evaluacion de riesgos en produccion.
- El idoma declarado es unicamente ingles ("en"); el rendimiento en otros idiomas, en particular castellano, no esta garantizado ni documentado.
- Tamano de 0,5 B: la capacidad de razonamiento, resolucion de problemas y coherencia de largo alcance es muy limitada. Riesgo de alucinacion alta, especialmente en preguntas factuales o de codigo.
- La model card no documenta el dataset de entrenamiento, la metodologia de abliteration ni los efectos colaterales (perdida de capacidades, mayor sesgo o deterioro en tareas especificas).
- Las cuantizaciones de 1 a 3 bits (i1-Q2_K_S, i1-IQ2*, i1-IQ1*, i1-Q3_K_S) degradan notablemente la calidad segun la propia nomenclatura del autor; para uso serio conviene Q4_K_M o superior.
- El repository ocupa 8,6 GB por la cantidad de variantes; descargar el fichero concreto que necesitas y no el repository completo.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los resultados de un modelo sin rechazos recae en el desplegador.
- No hay benchmarks publicados para este modelo ni para sus cuantizaciones; cualquier afirmacion de rendimiento comparativo debe tratarse como no verificada.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF
- Modelo base (sin cuantizar): https://huggingface.co/senbonzakura-ai/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated
- Quants estaticos del mismo modelo: https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-GGUF
- Vista general y lista de descargas: https://hf.tst.eu/model#Qwen2.5-0.5B-Instruct-Senbonzakura-Abliterated-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
