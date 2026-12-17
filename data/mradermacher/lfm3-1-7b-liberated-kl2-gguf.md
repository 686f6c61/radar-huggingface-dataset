# mradermacher/LFM3-1.7B-liberated-kl2-GGUF

## Resumen

LFM3-1.7B-liberated-kl2-GGUF es la coleccion de cuantizaciones en formato GGUF del modelo LFM3-1.7B-liberated-kl2, un modelo de lenguaje de 1.728 millones de parametros desarrollado por el usuario mrsirg97-rgb a partir de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI. Esta version concreta ha sido cuantizada por mradermacher, conocido por publicar cuantizaciones GGUF de modelos open source para su uso en herramientas como llama.cpp, Ollama o LM Studio.

El modelo esta orientado a despliegue en el borde (edge) y a tareas conversacionales con soporte de tool calling, segun los tags de la model card. La variante "liberated-kl2" hace referencia a un ajuste o "liberacion" del modelo base con anclaje KL (kl-anchored), una tecnica de regularizacion que busca preservar el comportamiento del modelo original durante el proceso de ajuste. El modelo soporta 16 idiomas, incluyendo espanol, ingles, chino, arabe, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco.

Su relevancia radica en que ofrece un modelo compacto de 1.7B parametros con capacidades conversacionales y de tool calling, cuantizado en multiples niveles de precision (desde Q2_K de 0.9 GB hasta f16 de 3.6 GB), lo que permite ejecutarlo en hardware de consumo como GPUs de gama media o incluso CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid Foundation Model 3 (LFM3), arquitectura propia de Liquid AI; detalles especificos no disponibles |
| Parametros totales | 1.728.801.600 (aproximadamente 1.7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa safetensors/transformers |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI, una arquitectura disenada especificamente para despliegue en dispositivos de borde. Los tags indican "liquid", "lfm3" y "edge", lo que sugiere que emplea los mecanismos de Liquid Neural Networks o arquitecturas hibridas caracteristicas de Liquid AI, aunque la model card no proporciona detalles tecnicos sobre la arquitectura interna (si es transformer puro, hibrida con SSM o basada en liquid neural networks).

La variante "liberated-kl2" indica un proceso de ajuste con anclaje KL (KL-anchored), una tecnica que regulariza el entrenamiento para mantener la distribucion de probabilidad del modelo cercana a la del modelo original, evitando deriva en el comportamiento. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El tag "custom_code" sugiere que el modelo requiere codigo personalizado para su carga en transformers.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Soporte de tool calling / function calling, segun el tag "tool-calling".
- Capacidades multilingues en 16 idiomas (ingles, espanol, chino, arabe, frances, aleman, italiano, japones, coreano, portugues, vietnamita, tailandes, indonesio, hindi, ruso y polaco).
- Orientado a despliegue en el borde (edge), lo que implica eficiencia computacional para dispositivos con recursos limitados.
- Razonamiento y generacion de codigo: no se especifica explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: el modelo, con 1.7B parametros y cuantizaciones desde 0.9 GB, puede ejecutarse en moviles, Raspberry Pi o mini-PCs para proporcionar asistencia conversacional offline sin depender de la nube.
- Integracion de tool calling en agentes ligeros: el soporte de function calling permite construir agentes que invoquen APIs externas (calendario, correo, busquedas) en entornos con recursos limitados, como aplicaciones de escritorio o IoT.
- Atencion al cliente automatizada multilingue: los 16 idiomas soportados permiten desplegar un chatbot de soporte en mercados internacionales con un unico modelo compacto, reduciendo costes de infraestructura.
- Generacion de texto en aplicaciones de productividad offline: procesadores de texto, correctores o asistentes de escritura que funcionan sin conexion gracias a las cuantizaciones Q4_K_M (1.2 GB) ejecutables en CPU.
- Prototipado rapido de aplicaciones LLM: investigadores y desarrolladores pueden usar las cuantizaciones GGUF con llama.cpp u Ollama para iterar rapidamente en diseno de prompts y flujos conversacionales antes de escalar a modelos mayores.
- Educacion e investigacion en IA: el modelo sirve como banco de pruebas para estudiar tecnicas de cuantizacion (comparando Q2_K frente a Q8_0), ajuste con anclaje KL y comportamiento de modelos compactos en tareas de tool calling.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, el modelo permite procesar datos sensibles (documentos medicos, legales) sin enviarlos a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q2_K (0.9 GB de pesos), 1.2-1.5 GB para Q4_K_M/Q5_K_M, 1.9 GB para Q8_0 y 3.6 GB para f16, mas overhead de contexto KV cache (variable segun longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar las cuantizaciones Q4_K_M o Q5_K_M; GPUs como RTX 3060, RTX 4060, GTX 1660 o superiores son suficientes. Para f16 se recomienda al menos 6 GB de VRAM.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media o superior, e incluso en iGPUs con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF. El modelo base (no cuantizado) usa transformers con custom_code.
- Latencia y throughput estimados: no disponibles. En GPU de gama media se espera una generacion de decenas de tokens por segundo para cuantizaciones Q4_K_M, pero no hay datos publicados que lo confirmen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-liberated-kl2-GGUF | 1.7B | No disponible | lfm1.0 | GGUF | Modelo de borde con tool calling, 16 idiomas |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (tipico) | Apache 2.0 | GGUF, safetensors | Alternativa popular de 1.5B con buen rendimiento multilingue |
| Llama-3.2-1B-Instruct | 1.2B | 128K (tipico) | Llama 3.2 Community | GGUF, safetensors | Modelo compacto de Meta con contexto largo |
| Gemma-2-2B-it | 2.6B | 8K (tipico) | Gemma Terms | GGUF, safetensors | Modelo de Google de tamano similar |

Nota: los datos de contexto de los modelos comparables son aproximados y pueden variar segun la version; no se dispone de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al ser un modelo ajustado ("liberated"), el proceso de ajuste podria introducir o amplificar sesgos respecto al modelo original.
- Riesgo de alucinacion: como todo modelo de 1.7B parametros, el riesgo de alucinacion es significativo, especialmente en tareas que requieren conocimiento factual extenso.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; aunque soporta 16 idiomas, el rendimiento puede variar significativamente entre ellos (los modelos compactos suelen tener peor rendimiento en idiomas de bajos recursos como tailandes o hindi).
- Restricciones de licencia: la licencia lfm1.0 es una licencia "other" que debe revisarse antes de uso comercial; no se garantiza que permita uso comercial sin condiciones adicionales.
- Caveats para produccion: el tag "custom_code" implica que la carga del modelo base en transformers requiere codigo personalizado (trust_remote_code); las cuantizaciones GGUF no tienen este problema en llama.cpp. La variante "liberated" no es un modelo oficial de Liquid AI, sino un ajuste de terceros, por lo que no cuenta con el respaldo ni las garantias del modelo original. No hay informacion sobre el proceso de cuantizacion mas alla de que son cuantizaciones estaticas (sin imatrix/weighted quants disponibles por el momento).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/mradermacher/LFM3-1.7B-liberated-kl2-GGUF
- Modelo base: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#LFM3-1.7B-liberated-kl2-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
