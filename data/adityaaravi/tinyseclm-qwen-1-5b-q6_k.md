# adityaaravi/TinySecLM-Qwen-1.5B-Q6_K

## Resumen

TinySecLM-Qwen-1.5B-Q6_K es un clasificador de phishing en formato GGUF creado por el investigador adityaaravi como adaptación del modelo base Qwen/Qwen2.5-1.5B-Instruct. El proyecto TinySecLM explora cuán pequeño puede ser un detector de phishing sin perder el contexto que hace sospechoso a un mensaje, abarcando correo electrónico, SMS y conversaciones cortas, con mediciones de compromiso en un iPhone.

El modelo se obtiene mediante ajuste LoRA de rango 8 sobre las 28 capas de atención del modelo base en precisión NF4 con doble cuantización, seguido de la fusión del adaptador sobre el checkpoint de cuantizado a Q6_K. El resultado es un GGUF autónomo de 1.213,8 MiB con tokenizador embebido, orientado a inferencia en dispositivos y a llama.cpp. Es relevante porque demuestra que un modelo de 1,5B parámetros puede alcanzar el 95,12% de precisión en un conjunto de validación de 5.000 correos equilibrados, con inferencia local en un iPhone 16 en un tiempo mediano de 2,57 segundos.

Se trata de un modelo de investigación con clasificación advisory, no de un sistema de seguridad listo para producción. La ventana de contexto efectiva está limitada a 1.152 tokens (con rechazo de entradas superiores a 1.024 tokens) y el autor advierte explícitamente de que las predicciones no deben usarse solas para bloquear mensajes, autorizar pagos ni confiar en enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), 28 capas de atención, con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.152 tokens configurados en el ejemplo; rechazo de entradas > 1.024 tokens |
| Tipos de cuantizacion | Q6_K (GGUF); entrenamiento original en NF4 con doble cuantización |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tokenizador embebido) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct (commit 989aa7980e4cf806f80c7fef2b1adb7bc71aa306), un transformer decoder-only de 28 capas de atención y 1,54B parámetros. A todas las 28 capas de atención se les aplicó un adaptador LoRA de rango 8 (alpha 16, dropout 0,05) sobre las proyecciones Q, K, V y output, durante 240 pasos de optimizador con batch efectivo 8, learning rate 0,0001, warmup del 3% y semilla 42. El entrenamiento se ejecutó en una NVIDIA L4 con NF4 y doble cuantización, cómputo en BF16, PyTorch 2.8.0, Transformers 4.57.6, PEFT 0.18.0 y bitsandbytes 0.48.2. Tras el entrenamiento, el adaptador se fusionó sobre el modelo base des-cuantizado y el checkpoint autónomo se cuantizó a Q6_K con matriz de importancia (imatrix), generando un GGUF de 1.213,8 MiB que incluye los datos del tokenizador.

Los datos de entrenamiento provienen del split de entrenamiento MeAJOR v2.0 por content-hash (87.012 correos). Se tomó una muestra con semilla 42 de 1.200 correos por etiqueta, que arrojó 2.109 secuencias elegibles tras excluir conversaciones completas de más de 1.024 tokens. El split de test protegido no se tocó. El prompt esperado sigue la plantilla de chat de Qwen con una plantilla de usuario (phishing_binary_v1.txt) que incluye la conversación, y el modelo produce una salida JSON con las claves `label` (benign o phishing) y `risk_score` (0 a 1, sin calibrar). Se recomienda decodificación greedy, temperatura 0 y hasta 128 tokens generados.

## Capacidades

- Clasificación binaria de phishing en correos electrónicos, SMS y conversaciones cortas, con etiqueta benign/phishing y una puntuación de riesgo numérica (no calibrada).
- Generación de salida estructurada en JSON (claves `label` y `risk_score`) siguiendo una plantilla de prompt concreta.
- Procesamiento de contexto conversacional en formato de turnos (`[0] sender: ...`), con hasta 1.024 tokens de entrada.
- Soporte de plantilla de chat estilo Qwen (`im_start` / `im_end`).
- Capacidad conversacional heredada del modelo base Instruct, aunque orientada a la tarea de clasificación.
- No dispone de capacidades de visión, audio, tool calling ni agentes; no es un modelo multimodal.
- Soporte de inferencia local y en dispositivo vía llama.cpp (probado con llama-cpp-python 0.3.38 y llama.cpp nativo en Metal).
- Compatible con endpoints inference-style (endpoints_compatible en los tags del Hub).

## Casos de uso

- Filtrado previo de correo corporativo: el modelo clasifica cada correo entrante como benign o phishing con una puntuación de riesgo, y puede integrarse como primera capa de un pipeline de correo que derive a revisión humana los mensajes con riesgo medio o alto. Su 95,12% de precisión en MeAJOR lo hace útil como señal auxiliar, no como decisor único.
- Detección de smishing en SMS: el modelo se entrenó con mensajes SMS y conversaciones cortas; puede ejecutarse en el propio teléfono (demo en iPhone 16 con 2,57 s de mediana) para alertar al usuario antes de que pulse un enlace.
- Aplicaciones de mensajería con privacidad: al ser un GGUF autónomo con inferencia local vía llama.cpp, permite clasificar mensajes sin enviarlos a un servidor externo, algo crítico en aplicaciones de mensajería cifrada o empresas con requisitos de soberanía de datos.
- Investigación sobre seguridad en dispositivos: el proyecto mide cómo se degrada la clasificación al reducir el tamaño y el contexto, lo que sirve a investigadores que estudian el compromiso entre precisión, tamaño del modelo y latencia en hardware móvil.
- Evaluación de campañas en archivos históricos: el modelo puede aplicarse a corpus de correo como el archivo de phishing de José Nazario o SpamAssassin para medir cobertura y falsos positivos sobre fuentes distintas a las de entrenamiento (se reportan 44/64 y 6/64 respectivamente).
- Prototipado de asistentes de seguridad en interfaz de usuario: la salida JSON con etiqueta y puntuación permite construir barras de riesgo o avisos graduales en clientes de correo o navegadores, con revisión manual posterior.
- Baseline académico de referencia: es un checkpoint reproducible (semilla 42, detalles de entrenamiento y datos publicados) para comparar técnicas de cuantización y ajuste en tareas de detección de fraude en texto.

## Benchmarks y rendimiento

### Validación en MeAJOR email (5.000 correos equilibrados)

| Métrica | Valor |
|---|---:|
| Accuracy | 95,12% |
| Precision | 95,05% |
| Recall | 95,20% |
| F1 | 0,9512 |
| FPR | 4,96% |
| FNR | 4,80% |
| Muestras válidas | 5000/5000 |

Ejecutado en NVIDIA L4 con decodificación greedy y hasta 128 tokens generados.

### Evaluación en fuentes externas (Joseph Nazario 2023 + SpamAssassin easy_ham_2)

| Métrica | Valor |
|---|---:|
| Accuracy | 79,69% |
| Precision | 88,00% |
| Recall | 68,75% |
| F1 | 0,7719 |
| FPR | 9,38% |
| FNR | 31,25% |
| Muestras válidas | 128/128 |

64 correos de phishing y 64 legítimos; ejecutado con llama.cpp nativo en Metal. Cada clase proviene de una fuente y periodo distintos, por lo que las cifras pueden reflejar diferencias de estilo.

### Otros resultados reportados

- Desafío de contexto sintético: 28 de 36 pares resueltos.
- Conjunto de estafas financieras: 45 de 165 mensajes legítimos marcados como phishing (falsos positivos).
- Latencia en iPhone 16: mediana de 2,57 segundos desde compartir un mensaje sintético corto hasta ver el resultado, en seis lanzamientos en frío (el SO puede cachear el modelo entre lanzamientos).

No se han publicado resultados en benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 1.213,8 MiB (Q6_K), aproximadamente 1,3 GB en disco, dato coherente con el tamaño del repositorio.
- VRAM estimada para inferencia: alrededor de 1,5 a 2 GB con Q6_K, más el overhead de la KV cache y el runtime (el ejemplo usa n_ctx=1152, lo que mantiene el consumo bajo). Al ser un modelo denso de 1,54B parámetros, cabe en cualquier GPU con 4 GB o más.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento y evaluación), cualquier GPU consumer con ≥ 4 GB (GTX 1660, RTX 3060, RTX 4060, RTX 4090), y Apple Silicon vía Metal (probado en iPhone 16 y en llama.cpp nativo con Metal).
- Cabe en GPU de consumo: sí, incluidas GPUs de gama baja y móviles modernos.
- Opciones de despliegue: llama.cpp (nativo y llama-cpp-python 0.3.38), cualquier frontend que consuma GGUF; el tokenizador va embebido, por lo que no requiere archivos externos.
- Latencia y throughput: mediana de 2,57 s en iPhone 16 (seis lanzamientos en frío, con posibilidad de caché del modelo entre lanzamientos). No se reportan cifras de throughput en GPU en la información disponible.
- CPU-only: viable en teoría con llama.cpp por el tamaño reducido, aunque no se reportan tasas de tokens/s medidas en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| TinySecLM-Qwen-1.5B-Q6_K | 1,54B | 1.152 tokens (1.024 de entrada) | Clasificación de phishing (binaria + score) | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | Propósito general (chat, código, razonamiento) | Apache 2.0 | Hugging Face, safetensors/GGUF |
| Modelos de clasificación de phishing no basados en LLM (p. ej. clasificadores BERT o de reglas) | No disponible | No disponible | Clasificación de phishing | Variable | No disponible en la información proporcionada |
| Modelos detectoras de spam/phishing propietarios (correo comercial) | No disponible | No disponible | Clasificación de spam/phishing | Propietaria | No disponible |

El principal comparador natural es el propio Qwen2.5-1.5B-Instruct: TinySecLM reemplaza el comportamiento generalista por uno especializado en phishing con JSON estructurado, sacrificando contexto largo (32.768 tokens en el base frente a 1.152 configurados aquí) y flexibilidad conversacional. No se dispone de cifras de benchmarks en la información proporcionada para comparar directamente con clasificadores específicos de phishing.

## Limitaciones y advertencias

- El propio autor indica que los resultados de validación no establecen seguridad en una bandeja de entrada real: las campañas actuales, el contexto del remitente, el historial ausente, la redacción adversarial y los cambios de idioma alteran el rendimiento.
- La precisión cae del 95,12% en MeAJOR al 79,69% con recall del 68,75% en fuentes externas (Nazario y SpamAssassin). La generalización a dominios distintos es limitada.
- El `risk_score` no está calibrado; no debe interpretarse como probabilidad.
- La clasificación es advisory: nunca debe usarse sola para bloquear mensajes, autorizar pagos o confiar en un enlace. Hay que revisar las predicciones manualmente.
- Cualquier excepción o generación mal formada debe tratarse como resultado no concluyente; la salida esperada es JSON estricto con label benign/phishing y score entre 0 y 1.
- Riesgo de alucinación y datos residuales de entrenamiento: el modelo puede retener información de entrenamiento, por lo que se recomienda inferencia local con consentimiento y sin registrar mensajes ni salidas.
- Sesgos y restricciones de idioma: solo se soporta inglés; no se documentan sesgos específicos, pero el entrenamiento se basa en el corpus MeAJOR y dos fuentes de correo con estilos concreto (Joseph Nazario 2023 y SpamAssassin), lo que introduce sesgo de estilo y periodo.
- Licencia Apache 2.0: permite uso comercial siempre que se respeten los términos de atribución del modelo base y del adaptador; sin embargo, la naturaleza de investigación del modelo desaconseja su despliegue en producción sin validación propia.
- La cuantización Q6_K introduce una pequeña degradación adicional; los benchmark reportados corresponden a este checkpoint concreto y greedy decoding, no a otros métodos de decodificación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adityaaravi/TinySecLM-Qwen-1.5B-Q6_K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Repositorio GitHub del proyecto: https://github.com/AdityaaRavi/TinySecLM
- Sitio web del proyecto: https://adityaaravi.com/TinySecLM/
- Resultados de investigación: https://adityaaravi.com/TinySecLM/#training
- Demo en iPhone: https://adityaaravi.com/TinySecLM/#phone
- Estudio de transferencia a estafas financieras: https://github.com/AdityaaRavi/TinySecLM/blob/main/docs/research/scam_transfer.md
- Archivo de phishing de José Nazario (2023): https://monkey.org/~jose/phishing/
- Corpus Apache SpamAssassin easy_ham_2: https://spamassassin.apache.org/old/publiccorpus/
