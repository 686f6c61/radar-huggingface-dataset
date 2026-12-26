# lakshyaaaa/wary-small

## Resumen

Wary-small es un clasificador de texto en ingles basado en BERT-mini (4 capas, 256 de dimension oculta, 11,17 millones de parametros) afinado para etiquetar mensajes como `safe`, `spam` o `scam`. Lo publica lakshyaaaa como parte del proyecto Wary (https://github.com/lakshya-rohila/wary), una herramienta orientada a la deteccion en dispositivo de estafas por SMS, WhatsApp y chats, con variantes cuantizadas para Python, navegador, Node y movil.

El modelo resuelve un problema concreto de privacidad: clasificar mensajes potencialmente fraudulentos sin enviar el contenido a un servidor. Con un ONNX int8 de 11,4 MB y unos 0,8 ms por mensaje en CPU de portatil, es viable ejecutarlo localmente en el propio dispositivo. La version 0.1.0 se publico el 26 de diciembre de 2026 y declara licencia Apache-2.0.

Es relevante para desarrolladores que necesitan un filtro ligero de phishing, smishing y spam en ingles, con umbrales calibrados para limitar falsos positivos sobre mensajes legitimos (0,4 % de mensajes seguros marcados como estafa en el conjunto de prueba real). Requiere una normalizacion previa del texto (minusculas y sustitucion de URL, importes, telefonos y codigos por tokens) antes de la tokenizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-mini (4 capas, 256 de dimension oculta) |
| Parametros totales | 11.171.331 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento; dato en `wary.json`) |
| Tipos de cuantizacion | int8 ONNX (11,4 MB), fp32 ONNX (45 MB), safetensors en PyTorch |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (modelo base MIT) |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

| Parametro adicional | Valor |
|---|---|
| Pipeline | text-classification |
| Etiquetas | `safe`, `spam`, `scam` (la capa de veredicto de Wary anade `suspicious`) |
| Tokenizador | WordPiece, vocabulario de bert-base-uncased |
| Tamano del repositorio | 0,1 GB |
| Modelo base | prajjwal1/bert-mini |
| Libreria | transformers / transformers.js |

## Arquitectura y entrenamiento

El modelo parte de `prajjwal1/bert-mini`, un encoder BERT de 4 capas y 256 dimensiones ocultas, y se afina como clasificador de secuencias con tres clases (`safe`, `spam`, `scam`). El ajuste fino se realizo durante 10 epocas con AdamW, tasa de aprendizaje 1e-4 con planificador one-cycle, tamano de lote 32, entropia cruzada ponderada por clase y longitud maxima de 128 tokens, seleccionando la mejor epoca por macro-F1 de validacion.

Los datos de entrenamiento son los mismos que los de wary-tiny: 5.743 mensajes procedentes del Mendeley SMS Phishing Dataset (CC BY 4.0), el UCI SMS Spam Collection (CC BY 4.0) y mensajes sinteticos de estafa moderna, spam y mensajes legitimos de aspecto similar. Todo el texto se normaliza antes del entrenamiento (minusculas y reemplazo de enlaces, importes, telefonos y codigos por tokens como `<url>`, `<odd_tld>`, `<money>`, `<phone>` y `<code>`). No se menciona RLHF ni DPO. La capa de veredicto de Wary aplica umbrales calibrados en `wary.json` (por ejemplo, `thresholds.scam`) para marcar `suspicious` cuando la probabilidad de estafa supera el umbral aunque no sea la clase principal.

## Capacidades

- Clasificacion de texto en tres etiquetas: `safe`, `spam` y `scam`, con probabilidades por clase.
- Deteccion de phishing, smishing (SMS fraudulentos), spam y estafas de tipo "numero equivocado".
- Capa de veredicto `suspicious` con umbrales calibrados para no disparar con mas del 1 % de mensajes seguros de validacion.
- Salida con probabilidades y `reasons` (estas se generan con las caracteristicas legibles de wary-tiny).
- Ejecucion en dispositivo: Python (ONNX Runtime), navegador con transformers.js, Node y movil.
- Compartibilidad con el pipeline `text-classification` de Hugging Face Transformers.
- No soporta tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Filtrado local de SMS en aplicaciones de mensajeria: el modelo clasifica cada mensaje en unos 0,8 ms en CPU con ONNX int8, por lo que puede aplicarse en tiempo real a la bandeja de entrada sin salir del dispositivo.
- Extension de navegador o web app con transformers.js: la variante `q8` (11,4 MB) se ejecuta en el navegador para avisar de mensajes sospechosos en chats web sin enviar contenido a un servidor.
- Aplicaciones moviles con requisitos de privacidad: el modelo cabe en el presupuesto de memoria de un telefono y permite filtrar smishing sin conexion a red.
- Moderacion de chats y comentarios en comunidades en ingles: la etiqueta `spam` y `scam` permiten marcar o poner en cuarentena mensajes antes de mostrarlos.
- Paso previo en pipelines de seguridad (correo, mensajeria corporativa): un primer filtro barato que deriva solo los mensajes con p(scam) alta a analisis mas costosos.
- Sistemas de alerta anti-fraude en banca o telecomunicaciones: la capa de veredicto `suspicious` con umbral calibrado permite avisar al usuario sin bloquear automaticamente, reduciendo falsos positivos.

## Benchmarks y rendimiento

Evaluacion del modelo int8 distribuido, con intervalos de Wilson al 95 %:

| Metrica | Conjunto real de prueba (599) | Estilos nuevos de estafa, reservados (352) |
|---|---|---|
| Estafas avisadas (scam o suspicious) | 91,3 % (80-97 %) | 94,5 % (89-97 %) |
| Mensajes seguros mostrados como SCAM | 0,4 % (0,1-1,4 %) | 1,9 % (0,6-5,4 %) |
| Macro-F1 | 0,854 | 0,903 |
| Estafas de "numero equivocado" detectadas | - | 86 % |

Comparado con wary-tiny en los mismos conjuntos: mas estafas detectadas (91,3 % frente a 80,4 %) y menos falsos positivos en mensajes legitimos desconocidos (1,9 % frente a 6,2 %).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU usa 11,4 MB de pesos en int8 (aproximadamente 45 MB en fp32).
- GPU recomendadas: ninguna en particular; al ser un modelo de 11 millones de parametros puede ejecutarse en cualquier CPU, GPU integrada o movil.
- Compacidad en GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.), aunque no se aprovecha su paralelismo.
- Descripcion de despliegue: ONNX Runtime en Python (recomendado), transformers.js en navegador, Hugging Face `pipeline`, text-embeddings-inference por compatibilidad de endpoints.
- Latencia y throughput: alrededor de 0,8 ms por mensaje en int8 con ONNX Runtime en CPU de portatil; el throughput depende del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion de estafa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wary-small | 11,17 M | 128 tokens | 91,3 % en prueba real / 94,5 % en estilos nuevos | Apache-2.0 | Hugging Face (safetensors y ONNX) |
| wary-tiny | no disponible | no disponible | 80,4 % en prueba real | no disponible | Hugging Face (145 KB, sin dependencias) |
| prajjwal1/bert-mini | 11,17 M | 512 (BERT estandar) | no entrenado para estafa | MIT | Hugging Face |

No se dispone de datos para comparar con otros clasificadores de spam o phishing de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: Wary anade una nota de aviso para entradas en otros idiomas.
- Politica de etiquetas: los abridores de "numero equivocado" de aspecto inofensivo estan etiquetados como estafa, por lo que un "¿Eres Sarah?" genuino puede marcarse.
- Conjunto de prueba real pequeno (46 estafas), con intervalos de confianza amplios.
- Los estafadores adaptan sus mensajes; el modelo necesita reentrenamiento con reportes recientes.
- Es un ayudante, no una garantia: no presentar "safe" como prueba definitiva.
- Requiere normalizacion previa obligatoria; sin ella el rendimiento puede degradarse.
- Licencia Apache-2.0, con modelo base MIT, por lo que el uso comercial esta permitido respetando atribuciones.
- Riesgo de alucinacion no aplica al ser un clasificador; si existe riesgo de falsos positivos y falsos negativos.
