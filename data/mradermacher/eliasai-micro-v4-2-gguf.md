# mradermacher/EliasAI-Micro-v4.2-GGUF

## Resumen

EliasAI-Micro-v4.2-GGUF son cuantizaciones en formato GGUF del modelo ETME-TECH/EliasAI-Micro-v4.2, publicadas por el cuantizador mradermacher (nethype GmbH). Se trata de un modelo compacto orientado a edge computing, con aproximadamente 1.880 millones de parametros totales segun los metadatos del Hub y etiquetas que lo vinculan a la familia Qwen 3.5. Su licencia Apache 2.0 facilita el uso comercial y la redistribucion.

El modelo esta especializado en conversacion, razonamiento con modo de "thinking" (etiquetas think), tool calling y soporte MCP, con entrenamiento que segun las etiquetas incluye GRPO, SimPO y model soup. Esta orientado a entornos con recursos limitados, incluyendo Raspberry Pi, y su publicacion en GGUF busca facilitar el despliegue en llama.cpp, Ollama y similares.

La relevancia practica radica en que un modelo de este tamano, con soporte de tool calling y agentes, cabe en dispositivos de consumo y en placas tipo Raspberry Pi, lo que lo hace adecuado para asistentes locales, automatizacion embebida y prototipos sin dependencia de API en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (segun etiqueta "qwen3.5"; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (16 bpw) |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio cuantizado); modelo base en formato transformers/HF |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna en la documentacion disponible. Las etiquetas del modelo indican una base de la familia Qwen 3.5, con un tamano de aproximadamente 1,88 mil millones de parametros. Las etiquetas de entrenamiento mencionan GRPO, SimPO y model soup (fusion de pesos de modelos), lo que sugiere un proceso de ajuste por refuerzo (GRPO), preferencias (SimPO) y posterior combinacion de pesos, aunque no se dispone de datos sobre composicion del dataset, numero de tokens ni proceso de alineacion completo.

La ficha corresponde a las cuantizaciones GGUF generadas por mradermacher con quantize_version 2 y salida tensor-quantized; el autor original del modelo es ETME-TECH. No hay informacion disponible sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.) mas alla de las etiquetas indicadas.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento con modo de "thinking" (etiquetas think).
- Tool calling / function calling.
- Soporte de MCP (Model Context Protocol), segun etiquetas del modelo.
- Orientado a escenarios de agentes y razonamiento multi-paso (etiquetas reasoning y tool-calling).
- Adecuado para ejecucion en entornos edge y placas como Raspberry Pi (etiqueta dedicada).
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos edge: el modelo, al ser cuantizable a ~1,1-1,4 GB, se puede ejecutar en placas como Raspberry Pi o mini-pheriphericos, permitiendo conversacion bilingue aleman/ingles sin conexion a la nube.
- Automatizacion de agentes mediante tool calling: su soporte de function calling y MCP permite integrarlo en flujos que invocan herramientas externas (calendarios, API internas, archivos locales) en aplicaciones de escritorio o servidores domesticos.
- Razonamiento en entornos con privacidad estricta: al ejecutarse localmente con licencia Apache 2.0, es adecuado para procesar texto confidencial en sanidad, legal o administracion sin enviar datos a terceros.
- Prototipado rapido de aplicaciones conversacionales en GGUF: gracias a la disponibilidad de multiples cuantizaciones (Q4_K_S, Q4_K_M, Q8_0, f16) se puede iterar desde dispositivos modestos hasta pruebas de mayor calidad.
- Asistencia interna en empresas germanoparlantes: con idiomas de y en, puede cubrir casos de consulta documental interna o clasificacion de tickets en entornos de habla alemana.
- Integracion en pipelines de automatizacion domestica o industrial: el modelo puede actuar como capa de interpretacion de ordenes y llamadas a herramientas dentro de sistemas basados en mensajes o eventos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun tamano de archivo GGUF): ~1,1-1,4 GB en cuantizaciones Q2_K a Q4_K_M; ~1,5-1,7 GB en Q5 y Q6; ~2,1 GB en Q8_0; ~3,9 GB en f16. A esto se suma la memoria para el contexto KV, no cuantificada en la informacion disponible.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con >= 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.), especialmente con cuantizaciones Q4 o menores.
- Tambien puede ejecutarse en CPU (por ejemplo en Raspberry Pi con cuantizaciones bajas o moderadas), aunque no se especifican tasas de tokens por segundo.
- Opciones de despliegue: llama.cpp, Ollama (importando GGUF), servidores compatibles con GGUF; no se indica compatibilidad con vLLM o TGI para los GGUF, aunque el modelo base en transformers podria servir con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EliasAI-Micro-v4.2 (GGUF) | ~1,88 B | No disponible | Apache 2.0 | Aleman/ingles, tool calling, MCP, orientado a edge |
| Modelos Qwen 2.5/3.x de ~1,5-3 B | 1,5-3 B | Variable segun version | Apache 2.0 (segun familia) | Comparativa de referencia por la etiqueta qwen3.5; no se dispone de datos concretos de la arquitectura |
| Otros GGUF de ~2 B (p. ej. Gemma 2 2B) | ~2 B | Variable | Licencia propia de Gemma | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; los modelos comparables citados son referencias por tamano y categoria, no por rendimiento medido.

## Limitaciones y advertencias

- Idiomas: solo aleman e ingles; no hay soporte declarado para castellano ni otros idiomas, por lo que no es adecuado para produccion en espanol sin validacion previa.
- Tamano reducido (~1,88 B): probablemente menor capacidad de razonamiento y menor fiabilidad en tareas complejas; puede alucinar en preguntas factuales o de dominio especifico.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- Las cuantizaciones bajas (Q2_K, Q3_K) pueden degradar calidad; el propio autor marca Q3_K_M como "lower quality".
- No hay informacion sobre contexto maximo ni sobre sesgos conocidos.
- No se indica si el modelo base dispone de filtros de seguridad; en produccion habra que anadir moderacion.
- Aunque la licencia es Apache 2.0, conviene revisar la licencia del modelo base original ETME-TECH/EliasAI-Micro-v4.2 y las condiciones de los datos de entrenamiento (no disponibles).

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EliasAI-Micro-v4.2-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v4.2
- Vision general de quantizaciones del autor: https://hf.tst.eu/model#EliasAI-Micro-v4.2-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
