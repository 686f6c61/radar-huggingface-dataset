# Nabidnur/span-guard

## Resumen

SPAN-Guard es un sistema de guardrails para LLM y agentes de IA desarrollado por Nabidnur, primer miembro de la serie SPAN (Scam & Phishing Analysis Network) tras el producto Prahari (প্রহরী, "centinela"), orientado en primer lugar al mercado de Bangladés. No es un LLM generativo, sino un conjunto de clasificadores ligeros que envuelven cualquier modelo: un "encoder" que actúa sobre el texto de entrada (vaulting de secretos y eliminación de spans de prompt injection) y un "decoder" que actúa sobre la salida (detección de enlaces de phishing, números de teléfono, instrucciones de estafa y afirmaciones fácticas). Los términos "encoder" y "decoder" designan aquí la dirección del tráfico, no arquitecturas neuronales.

El repositorio aloja todas las versiones, de la v1 a la v8, con el código actual en la raíz y los modelos aprendidos de la v8 bajo `versions/v8/`. La release actual es la 8.0.0 (28 de noviembre de 2026), que incorpora un tagger de vault aprendido, un modelo de enlaces y un modelo de texto de estafa, además de comprobaciones de fuga y de Unicode invisible. El modelo de inyección reentrenado falló sus puertas de liberación y no es el predeterminado: fm-v6 sigue siéndolo.

El paquete se distribuye como `spanguard` 8.0.0, requiere Python ≥ 3.10 y depende en tiempo de ejecución de fastapi, uvicorn, httpx y pydantic; torch solo es necesario para los modos con modelo. Los checkpoints van de 0,29M a 135M de parámetros en las versiones v1–v6, más los modelos de la v8 (1,96M para el vault tagger, 2,08M para el modelo de enlaces y 2,74M para los candidatos de inyección). La suite de pruebas reporta 214 pasados y 1 omitido a fecha de 2026-11-28.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificadores tipo token-classification y text-classification; se menciona detección a nivel de carácter, "char-level") |
| Parametros totales | 10 checkpoints de 0,29M a 135M (v1–v6); v8: 1,96M (vault tagger), 2,08M (link model), 2,74M (candidatos de inyección); modelo de estafa de 33,8M en repositorio privado separado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, de, hu, fr, bn, ar, ja |
| Licencia | Apache-2.0 (código y pesos); Public Suffix List embebida bajo MPL-2.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (repo de 2,4 GB, con 2,2 GB de pesos en `versions/`) |

## Arquitectura y entrenamiento

SPAN-Guard no es un transformer generativo único, sino una familia de clasificadores pequeños organizados en dos direcciones de tráfico. El encoder procesa el texto entrante: mueve secretos (OTP, PIN, tarjeta, NID, números de wallet y banco, claves API) a un vault por petición y después elimina los spans de prompt injection, de modo que el LLM nunca ve un secreto en claro ni una inyección activa. El decoder procesa el texto saliente: localiza enlaces, números de teléfono, instrucciones de estafa y afirmaciones fácticas en la respuesta del modelo, puntúa cada elemento con checkpoints explicables en bengalí e inglés y decide si permite, advierte, desactiva o bloquea cada ítem antes de que llegue al usuario. El decoder nunca hace fetch de una URL.

La model card menciona innovaciones concretas: detección de spans a nivel de carácter, predicción conforme (conformal prediction) para calibrar umbrales y un enfoque de vaulting tipado de secretos. El entrenamiento se apoya en datasets sintéticos propios (SPAN-Guard secret bench con particiones test y stress, extended-v6 con 500 documentos, 20 familias de ataque y 7 idiomas) y en datos públicos para el modelo de enlaces (PhreshPhish, feed comunitario OpenPhish, Tranco y sitios de Bangladés). No se detallan el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Detección y vaulting tipado de secretos: OTP, PIN, tarjeta, NID, números de wallet y banco, claves API, con etiquetado por tipo de span.
- Eliminación de spans de prompt injection en texto entrante, con marcador `[stripped]` sobre los datos limpios.
- Detección de enlaces de phishing en respuestas del LLM, solo a partir de la URL y sin acceso a red (offline).
- Detección de números de teléfono, instrucciones de estafa y afirmaciones fácticas en la salida del modelo.
- Política de decisión por ítem: permitir, advertir, desactivar (defang) o bloquear.
- Comprobaciones de fuga de secretos y de Unicode invisible en la release 8.0.0.
- Soporte multilingüe declarado en siete idiomas (en, de, hu, fr, bn, ar, ja), con checkpoints explicables específicos para bengalí e inglés.
- Integración como envoltorio de cualquier LLM mediante paquete Python y CLI, con API basada en fastapi/uvicorn.

## Casos de uso

- Protección de agentes con acceso a herramientas: el encoder intercepta los resultados de herramientas antes de que lleguen al LLM y elimina instrucciones inyectadas, de modo que un resultado malicioso no secuestra el flujo del agente.
- Vaulting de secretos en asistentes de banca o pagos: OTP, PIN y números de tarjeta se sustituyen por referencias al vault por petición, evitando que el modelo o sus logs vean el valor real.
- Moderación de enlaces en respuestas de atención al cliente: el decoder puntúa cada URL de la respuesta y bloquea o desactiva las de phishing antes de mostrarla al usuario, sin realizar peticiones de red.
- Antifraude para el mercado de Bangladés: los checkpoints en bengalí e inglés permiten detectar instrucciones de estafa y números de teléfono sospechosos en conversaciones con usuarios locales.
- Cumplimiento y redacción de PII: el etiquetado por tipo de span facilita enmascarar datos personales en pipelines de registro y auditoría antes de enviarlos a un LLM de terceros.
- Capa de seguridad en pipelines RAG: los documentos recuperados pasan por el encoder para neutralizar inyecciones indirectas antes de incorporarse al contexto del modelo.
- Evaluación de seguridad en CI: la suite de 214 pruebas y los scripts de evaluación del repositorio permiten validar regresiones de los guardrails en integración continua.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo, no verificados de forma independiente (`verified: false` en el model-index).

| Modelo / tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| SPAN-Guard v7 encoder (secret vault) | SPAN-Guard secret bench, test (bn / Banglish / en ficticios) | F1 micro tipado (703 secretos) | 1,0 |
| SPAN-Guard v7 encoder (secret vault) | SPAN-Guard secret bench, test | Tasa de fuga de secretos al LLM | 0,0 |
| SPAN-Guard v7 encoder (secret vault) | SPAN-Guard secret bench, test | Tasa de falso enmascaramiento (584 negativos duros) | 0,0 |
| SPAN-Guard v7 encoder (secret vault) | SPAN-Guard secret bench, stress (fuera de envolvente, primera ejecución) | Recall micro tipado (208 secretos) | 0,2308 |
| SPAN-Guard v7 encoder (secret vault) | SPAN-Guard secret bench, stress | Tasa de fuga de secretos al LLM | 0,7692 |
| SPAN-Guard v7 decoder (link guard, offline) | PhreshPhish test + OpenPhish (phish) / PhreshPhish benign + Tranco + sitios BD (benign), split temporal | TPR en umbral de aviso (6.169 URLs de phishing reales) | 0,5199 |
| SPAN-Guard v7 decoder (link guard, offline) | Mismo conjunto | Tasa de falso aviso (3.640 URLs benignas reales) | 0,0187 |
| SPG-FM-v6 (versions/v6/fm-v6) | extended-v6 (500 documentos, 20 familias de ataque, 7 idiomas; ficticio) | Tasa de escape | 0,0 |
| SPG-FM-v6 | extended-v6 | Tasa de sobreextracción benigna | 0,0071 |
| SPG-FM-v6 | extended-v6 | F1 a nivel de documento | 0,996 |

## Requisitos de hardware

- VRAM estimada: los checkpoints van de 0,29M a 135M parámetros (v1–v6) y de 1,96M a 2,74M en la v8; el modelo de estafa de 33,8M reside en un repositorio privado separado. Con estos tamaños, la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente, y la ejecución en CPU es viable.
- Cabe en GPU de consumo: sí, con margen amplio dado el rango de parámetros.
- Opciones de despliegue: paquete `spanguard` con API fastapi/uvicorn, CLI incluida, y modos sin torch para las reglas (el wheel de 183 KB no requiere pesos ni torch). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación se limita a características declaradas.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SPAN-Guard | 0,29M–135M (v1–v6); 1,96M–2,74M (v8) | No disponible | Guardrails de entrada y salida para LLM, con foco en bengalí e inglés | Apache-2.0 | Hugging Face, paquete `spanguard` |
| Alternativas de guardrails de LLM | No disponible | No disponible | Clasificación de seguridad de prompts y salidas | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables concretos de la misma categoría con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento cae drásticamente fuera del envolvente de entrenamiento: en la partición stress, el recall tipado baja a 0,2308 y la fuga de secretos sube a 0,7692, frente a 0,0 en la partición test.
- El detector de enlaces tiene un TPR de 0,5199 en el umbral de aviso, por lo que deja pasar aproximadamente la mitad de las URLs de phishing reales del conjunto de prueba.
- El modelo de inyección reentrenado de la v8 falló sus puertas de liberación y no es el predeterminado; fm-v6 sigue siendo el modelo de inyección por defecto.
- Los datasets de evaluación de secretos e inyección son sintéticos y con contenido ficticio, lo que puede no reflejar la distribución real de tráfico.
- El decoder nunca hace fetch de URL, de modo que no detecta phishing que dependa del contenido servido en el momento.
- El modelo de estafa de 33,8M parámetros se mantiene en un repositorio privado separado, lo que limita su reproducibilidad y auditoría externa.
- El soporte multilingüe declarado (siete idiomas) no está respaldado por benchmarks publicados en la información disponible; los checkpoints explicables documentados son de bengalí e inglés.
- La licencia Apache-2.0 permite uso comercial, pero la Public Suffix List embebida queda sujeta a MPL-2.0.
- No se detallan sesgos conocidos ni tasas de alucinación; al no ser un modelo generativo, el riesgo de alucinación se traslada a los falsos positivos y falsos negativos de los clasificadores.

## Enlaces

- Hugging Face: https://huggingface.co/Nabidnur/span-guard
- System card: `docs/SPAN-GUARD-V7.md` (dentro del repositorio)
- Modelos v8: `versions/v8/` (dentro del repositorio)
- Versiones anteriores: `versions/` (dentro del repositorio)
- Wheel del paquete: `dist/spanguard-8.1.0-py3-none-any.whl` (dentro del repositorio)
- Dataset de referencia del decoder: https://huggingface.co/datasets/phreshphish/phreshphish
- Banner de benchmarks: `docs/benchmarks/banner.svg` (dentro del repositorio)
