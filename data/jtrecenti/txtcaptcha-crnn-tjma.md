# jtrecenti/txtcaptcha-crnn-tjma

## Resumen

`jtrecenti/txtcaptcha-crnn-tjma` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en el captcha de texto del buscador de jurisprudencia del Tribunal de Justiça do Maranhão (TJMA), accesible en `jurisconsult.tjma.jus.br` y su API `apijuris.tjma.jus.br`. Se trata de un ajuste fino (fine-tuning) del modelo base `jtrecenti/txtcaptcha-crnn`, desarrollado por el autor jtrecenti dentro del proyecto `txtcaptcha`, orientado a automatizar la lectura de captchas en los portales de los tribunales brasileños.

El modelo resuelve un problema muy concreto: extraer los cinco caracteres hexadecimales en minúscula que aparecen en imágenes JPEG de 150x44 píxeles con ruido de puntos y dos líneas de texto. Con 5.071.359 parámetros, es un modelo pequeño de tipo CRNN (red convolucional recurrente) con decodificación CTC, entrenado únicamente para portugués y distribuido con licencia MIT.

Su relevancia radica en que ofrece una tasa de acierto verificada contra el servidor real del 93,0% (186 de 200 captchas frescos), lo que lo convierte en una herramienta práctica para pipelines de consulta automatizada de jurisprudencia, aunque su alcance está estrictamente limitado a este captcha concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.071.359 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 150x44) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pt (portugues) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN (Convolutional Recurrent Neural Network) con decodificacion CTC, un esquema clasico para OCR de secuencias de texto en imagenes. La rama convolucional extrae caracteristicas visuales de la imagen de entrada y la rama recurrente modela la secuencia de caracteres, mientras que CTC permite alinear las predicciones con las etiquetas sin necesidad de segmentar cada caracter individualmente. El vocabulario heredado del modelo base cubre `0-9a-zA-Z`, aunque para este captcha concreto solo se usan los caracteres `[0-9a-f]` con longitud fija de 5.

El ajuste fino se realizo sobre 2.146 captchas descargados de la API en vivo el 22 de diciembre de 2026, etiquetados con la respuesta que el servidor incrusta en el JWT del captcha (32 de esas etiquetas fueron verificadas contra el servidor y todas fueron aceptadas). Del total, 1.946 se usaron para entrenamiento y 200 se reservaron para desarrollo. El proceso consistio en 10.000 pasos con batch size 64 partiendo del checkpoint unificado, optimizador AdamW, learning rate one-cycle hasta 5e-4 y pequenas perturbaciones afines aleatorias como aumento de datos. Los scripts y la receta completa estan disponibles en `scripts/tjma/` del repositorio `jtrecenti/txtcaptcha`.

## Capacidades

- Reconocimiento de texto en imagenes (image-to-text) de captchas del TJMA: cinco caracteres hexadecimales en minuscula sobre JPEG de 150x44 con ruido de puntos y dos lineas.
- Decodificacion CTC de secuencias de longitud fija (5 caracteres) con mascara configurable `[0-9a-f]`.
- Integracion mediante la libreria `txtcaptcha` con la funcion `decrypt("captcha.jpg", model="jtrecenti/txtcaptcha-crnn-tjma", mask="[0-9a-f]", length=5)`.
- Vocabulario completo `0-9a-zA-Z` heredado del modelo base, aunque restringido por mascara en la practica.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues mas alla del portugues.

## Casos de uso

- Consulta automatizada de jurisprudencia del TJMA: el modelo permite resolver el captcha de `jurisconsult.tjma.jus.br` y encadenar la peticion a la API `apijuris.tjma.jus.br` para descargar sentencias y acuerdos de forma programatica, con reintento automatico cuando el servidor rechaza una prediccion erronea (tasa de exito del 93,0% por intento).
- Investigacion academica en derecho brasileño: facilita la construccion de corpus de jurisprudencia del Tribunal de Justica do Maranhao para estudios cuantitativos, al eliminar la necesidad de resolucion manual de captchas en cada consulta.
- Monitorizacion de nuevas resoluciones: un pipeline periodico que consulta el buscador del TJMA y alerta sobre nuevas publicaciones puede usar este modelo para superar el captcha en cada ciclo sin intervencion humana.
- Integracion en herramientas de analisis legal: despachos y sistemas de gestion procesal que necesiten consultar el portal del TJMA desde sus propios flujos pueden incorporar el modelo como componente OCR dentro de un cliente HTTP.
- Benchmark y validacion de pipelines OCR: al ser un modelo pequeno (5,07 millones de parametros) con tasa de acierto medida contra servidor real, sirve como referencia para comparar enfoques de resolucion de captchas en entornos controlados.
- Extraccion de datos para transparencia judicial: proyectos civicos que auditan la actividad del TJMA pueden automatizar la recoleccion de resoluciones usando el modelo junto con politicas de rate limiting y reintento.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Desarrollo (200 captchas retenidos) | Exact match | 98,5% |
| Servidor en vivo (200 captchas frescos, 22-12-2026, 17:54-18:29 BRT) | Aceptacion del servidor | 93,0% (186/200) |

El autor advierte que el conjunto de desarrollo resulto mas facil que los captchas frescos (otros candidatos tambien cayeron entre 3 y 5 puntos), por lo que la cifra a esperar en produccion es el 93,0% del servidor en vivo. El servidor rechaza respuestas incorrectas, por lo que la estrategia recomendada es reintentar con un captcha nuevo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado que el modelo tiene 5,07 millones de parametros (aproximadamente 20 MB en precision completa float32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo puede ejecutarse en CPU sin problema para volumenes moderados.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors y uso mediante la libreria `txtcaptcha`, el despliegue tipico es un script Python con `torch`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un CRNN de OCR).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jtrecenti/txtcaptcha-crnn-tjma | 5.071.359 | Imagen 150x44, 5 caracteres `[0-9a-f]` | 93,0% aceptacion en servidor TJMA (200 captchas) | MIT | Hugging Face |
| jtrecenti/txtcaptcha-crnn | no disponible | no disponible (modelo base multi-sitio) | no disponible | MIT | Hugging Face |
| Otros modelos OCR genericos (p. ej. Tesseract, TrOCR) | no disponible | no disponible | no disponible para captchas con ruido | variable | variable |

El modelo base `jtrecenti/txtcaptcha-crnn` es la alternativa natural para otros sitios de tribunales brasileños, segun indica el autor. Los OCR genericos no estan evaluados en la informacion disponible para este tipo de captcha.

## Limitaciones y advertencias

- Solo funciona con el captcha del TJMA (`jurisconsult.tjma.jus.br` / `apijuris.tjma.jus.br`). El autor advierte explicitamente de que no debe usarse en otros sitios, ya que se ajusto sin reproducir los datasets originales; para otros sitios debe usarse `jtrecenti/txtcaptcha-crnn`.
- Tasa de acierto real del 93,0% por intento en captchas frescos, inferior al 98,5% del conjunto de desarrollo. Es necesario implementar reintento con captcha nuevo cuando el servidor rechace la respuesta.
- Es obligatorio pasar `mask="[0-9a-f]"` y `length=5` en la llamada a `decrypt`, porque el modelo conserva el vocabulario completo `0-9a-zA-Z` del modelo base y podria predecir caracteres fuera del alfabeto esperado.
- Riesgo de alucinacion en el sentido de predicciones incorrectas de caracteres cuando el ruido o la distorsion de la imagen son atipicos; no hay mecanismo de confianza documentado.
- Solo soporta portugues y no tiene capacidades de texto generativo, razonamiento ni tool calling.
- Uso etico y legal: la resolucion automatizada de captchas puede vulnerar los terminos de uso de los portales judiciales; el usuario debe verificar las condiciones del TJMA y las normativas aplicables antes de desplegarlo.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia; el autor no asume responsabilidad por el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jtrecenti/txtcaptcha-crnn-tjma
- Modelo base: https://huggingface.co/jtrecenti/txtcaptcha-crnn
- Repositorio del proyecto: https://github.com/jtrecenti/txtcaptcha
- Scripts de ajuste fino TJMA: `scripts/tjma/` en https://github.com/jtrecenti/txtcaptcha
- Portal del TJMA: https://jurisconsult.tjma.jus.br
- API del TJMA: https://apijuris.tjma.jus.br
