# mradermacher/Aurora_faustus-8B-LORABLATED-GGUF

## Resumen

Aurora_faustus-8B-LORABLATED-GGUF es la version cuantizada en formato GGUF del modelo Aurora_faustus-8B-LORABLATED, un modelo de lenguaje de 8.030.261.248 parametros (~8,03 mil millones) publicado por el usuario DreadPoor y convertido a GGUF por mradermacher. Se trata de un modelo resultante de un merge de modelos (etiquetas `mergekit` y `merge`), orientado a uso conversacional y entrenado o ajustado principalmente en ingles.

La relevancia de esta ficha radica en que ofrece el modelo en una amplia gama de cuantizaciones (desde Q2_K de 3,3 GB hasta f16 de 16,2 GB), lo que facilita su despliegue en hardware de consumo mediante llama.cpp u Ollama. La licencia Apache 2.0 permite uso comercial sin restricciones significativas, aunque el modelo tiene un historial de descargas muy bajo (33 descargas, 1 like) y no dispone de documentacion tecnica detallada sobre su entrenamiento, contexto o rendimiento.

El modelo esta pensado para tareas conversacionales en ingles y su valor practico depende en gran medida de la calidad del merge subyacente, que no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de merge de modelos; detalles no disponibles) |
| Parametros totales | 8.030.261.248 (~8,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base, DreadPoor/Aurora_faustus-8B-LORABLATED, es el resultado de un merge de modelos realizado con mergekit, segun las etiquetas del repositorio. No se dispone de informacion sobre la arquitectura exacta (tipo de atencion, uso de RoPE, GQA, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "LORABLATED" sugiere la fusion de adaptadores LoRA, pero este extremo no esta confirmado en la documentacion disponible.

La version GGUF ha sido generada por mradermacher mediante cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Aurora_faustus-8B-LORABLATED-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a instrucciones (perfil conversacional segun las etiquetas).
- Capacidades de codigo y matematicas: no documentadas; no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chat conversacional en ingles de proposito general: el modelo puede desplegarse con llama.cpp u Ollama usando cuantizaciones Q4_K_M (5,0 GB) o Q5_K_M (5,8 GB) para mantener conversaciones multi-turno en ingles, aprovechando su perfil conversacional declarado.
- Prototipado local en estaciones de trabajo con GPU de consumo: al caber en GPUs con 8 GB de VRAM en cuantizacion Q4, es adecuado para experimentar con merges de modelos sin necesidad de infraestructura en la nube.
- Evaluacion de tecnicas de merge: investigadores interesados en el efecto de mergekit y LoRA fusionados pueden usar este modelo como caso de estudio comparando cuantizaciones y variantes i1.
- Generacion de texto offline en entornos sin conexion: la disponibilidad en GGUF permite ejecutar el modelo en portatiles o equipos sin acceso a APIs externas.
- Base para fine-tuning posterior en ingles: al estar bajo Apache 2.0 y en formato transformers el modelo base, puede servir como punto de partida para ajustes especificos de dominio.
- Pruebas de integracion en pipelines con llama.cpp: util para validar infraestructura de inferencia local (servidores compatibles con la API de OpenAI mediante llama.cpp server) antes de migrar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano del fichero GGUF mas overhead de contexto):
  - Q2_K (3,3 GB): ~4 GB de VRAM.
  - Q4_K_M (5,0 GB): ~6 GB de VRAM.
  - Q5_K_M (5,8 GB): ~7 GB de VRAM.
  - Q8_0 (8,6 GB): ~10 GB de VRAM.
  - f16 (16,2 GB): ~18 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias para un modelo de 8B.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas usando Q4_K_M o inferiores; en GPUs de 6 GB con Q3 o Q2.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede ejecutarse con transformers y probablemente con vLLM/TGI en formato original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurora_faustus-8B-LORABLATED-GGUF | ~8,03B | No disponible | No disponible | Apache 2.0 | GGUF en HF |
| Llama 3 8B Instruct | ~8B | 8.192 tokens | Benchmarks publicados | Llama 3 Community License | GGUF y transformers en HF |
| Mistral 7B Instruct | ~7,2B | 32.768 tokens | Benchmarks publicados | Apache 2.0 | GGUF y transformers en HF |
| Gemma 2 9B | ~9B | 8.192 tokens | Benchmarks publicados | Gemma Terms of Use | GGUF y transformers en HF |

La comparativa se limita a modelos de tamano similar; no hay datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un merge sin model card detallada, no hay informacion sobre sesgos.
- Riesgo de alucinacion: no evaluado; modelos de 8B sin benchmarks publicados presentan riesgo desconocido.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion.
- Caveats para produccion: la ausencia de benchmarks, de documentacion de entrenamiento y el bajo numero de descargas (33) hacen desaconsejable su uso en produccion sin evaluacion previa propia; el modelo es un merge experimental de origen comunitario.
- La calidad de las cuantizaciones Q2 y Q3 puede degradar notablemente el rendimiento; se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Aurora_faustus-8B-LORABLATED-GGUF
- Modelo base: https://huggingface.co/DreadPoor/Aurora_faustus-8B-LORABLATED
- Cuantizaciones i1 (imatrix): https://huggingface.co/mradermacher/Aurora_faustus-8B-LORABLATED-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Aurora_faustus-8B-LORABLATED-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
