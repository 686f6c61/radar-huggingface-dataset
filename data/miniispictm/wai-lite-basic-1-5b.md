# MINIISPICtm/WAI-Lite-Basic-1.5b

## Resumen

WAI-Lite-Basic-1.5b es un ajuste fino (finetune) del modelo Qwen2.5-1.5B-Instruct desarrollado por el equipo MINIISPIC GROUP TM. Se distribuye como un modelo compacto de 1.500 millones de parámetros orientado a generación de texto, código sencillo y tareas conversacionales, con especial énfasis en el idioma ruso y el inglés. Su propósito declarado es el despliegue local en dispositivos con recursos limitados.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) del modelo base de Alibaba Cloud y conserva su licencia Apache 2.0. Se publica principalmente en formato GGUF, lo que facilita su ejecución mediante Ollama y llama.cpp sin necesidad de infraestructura de GPU dedicada. El repositorio ocupa aproximadamente 1,1 GB.

Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva para inferencia en el borde (edge) con soporte nativo de ruso, un idioma menos cubierto en modelos pequeños de propósito general. No obstante, el modelo cuenta con cero descargas y cero valoraciones en el momento de redactar esta ficha, y no se han publicado detalles sobre el proceso de ajuste ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ruso, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,1 GB); safetensors no publicado en el repo |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, tomado directamente de Qwen2.5-1.5B-Instruct. No se documenta ninguna modificación estructural respecto al modelo base: no hay mezcla de expertos, ni atención lineal, ni capas SSM. El ajuste fino se realizó presumiblemente sobre el checkpoint instruct de Qwen, aunque la model card no especifica el corpus, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado.

Tampoco se detalla el uso de decodificación especulativa ni otras optimizaciones de inferencia. La única información técnica concreta es la presencia de la etiqueta "imatrix" en los metadatos, lo que sugiere que las cuantizaciones GGUF publicadas se generaron con matrices de importancia (importance matrix) para preservar la calidad en precisión reducida. El resto de detalles de entrenamiento debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Generación de código sencillo, según declara el autor ("простой код").
- Tareas de diálogo y asistencia general.
- Inferencia local en dispositivos con recursos limitados (orientación explícita del autor).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con el ecosistema llama.cpp/Ollama.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no declarado).
- Modo thinking, visión o audio: no disponible (no declarado).

## Casos de uso

- Asistente conversacional local en ruso: el modelo puede mantener diálogos multi-turno en ruso en un portátil o mini-PC sin GPU dedicada, aprovechando su tamaño de 1,78 B parámetros y su formato GGUF.
- Generación de código auxiliar en entornos con recursos escasos: útil para autocompletar fragmentos, escribir scripts cortos o explicar código en inglés y ruso dentro de editores ligeros.
- Chatbot de atención al cliente en ruso para pymes: al ejecutarse en local, permite desplegar un bot de primera línea sin costes de API y con control total sobre los datos del usuario.
- Prototipado rápido de aplicaciones NLP: sirve como modelo de referencia para validar pipelines de generación antes de migrar a modelos mayores, gracias a su licencia Apache 2.0 y su facilidad de despliegue con Ollama.
- Traducción y reescritura bilingüe ruso-inglés: adecuado para tareas de post-edición, resumen o reformulación de textos cortos en ambos idiomas.
- Procesamiento de texto en el borde (edge computing): integrable en dispositivos IoT o embebidos con poca memoria, donde modelos de 7 B o superiores no caben.
- Filtrado y clasificación de textos breves: puede emplearse para etiquetar o moderar mensajes cortos en ruso en entornos con latencia y memoria restringidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del modelo (1,78 B parámetros) y el repo GGUF de 1,1 GB, se estima que las cuantizaciones de 4 bits ocupan en torno a 1 GB y las de 8 bits en torno a 2 GB, aunque estas cifras son estimaciones y no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder ejecutar cuantizaciones de 4 bits; una RTX 3060, RTX 4060 o superior ofrece margen holgado.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 4-8 GB de VRAM, así como en CPU.
- Opciones de despliegue: Ollama (`ollama run hf.co/MINIISPICtm/WAI-Lite-Basic-1.5b`) y llama.cpp (`llama-cli -hf MINIISPICtm/WAI-Lite-Basic-1.5b`), según la model card. vLLM y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WAI-Lite-Basic-1.5b | 1,78 B | No disponible | Ru, en | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens (según ficha oficial de Qwen) | Multilingüe (incluye ru, en) | Apache 2.0 | Safetensors, GGUF |
| Qwen2.5-1.5B (base) | 1,54 B | 32.768 tokens | Multilingüe | Apache 2.0 | Safetensors, GGUF |

La comparación con otros ajustes finos de la misma categoría no está disponible, ya que no se han publicado métricas de rendimiento para WAI-Lite-Basic-1.5b. Frente a su modelo base, la diferencia principal es la orientación declarada al ruso y la distribución exclusiva en GGUF, aunque el contexto efectivo del ajuste no se documenta.

## Limitaciones y advertencias

- No se han publicado evaluaciones de sesgo, toxicidad ni alucinación; el riesgo de alucinación es presumiblemente similar al de un modelo de 1,5 B, es decir, elevado en tareas de conocimiento factual.
- El ajuste fino no documenta el corpus utilizado, por lo que se desconoce si el modelo ha sufrido degradación en capacidades generales respecto a Qwen2.5-1.5B-Instruct.
- La longitud de contexto no está especificada; no debe asumirse la ventana de 32.768 tokens del modelo base sin verificación empírica.
- Solo se declaran ruso e inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea inferior al del modelo base multilingüe.
- El modelo tiene cero descargas y cero valoraciones, y fue creado y actualizado el mismo día (9 de diciembre de 2026), lo que indica ausencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser una obra derivada de Qwen2.5-1.5B-Instruct debe conservarse el aviso de autoría de Alibaba Cloud incluido en los ficheros LICENSE y NOTICE del repositorio.
- No se declara soporte de tool calling ni de agentes; no debe asumirse en producción sin pruebas.
- Al distribuirse solo en GGUF, la integración con frameworks que requieren safetensors (por ejemplo, vLLM o TGI) no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MINIISPICtm/WAI-Lite-Basic-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Sitio del autor: https://miniispic.site
