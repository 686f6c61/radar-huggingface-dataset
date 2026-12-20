# fidetype/toronto-semg-cnn

## Resumen

`toronto-semg-cnn` es un clasificador de pulsaciones de teclado a partir de electromiografía de superficie (sEMG) del antebrazo, desarrollado por el proyecto fidetype como parte de su kit de herramientas abierto para interfaces cerebro-máquina y cuerpo-máquina. Recibe 16 canales de sEMG muestreados a 2 kHz (decimados a 1 kHz) y devuelve, para cada pulsación, una distribución sobre 27 clases: las letras de la «a» a la «z» y el espacio.

El modelo es una red convolucional unidimensional pequeña (unos 634 KB de pesos en formato NumPy `.npz`) entrenada sobre el primer día de los 19 participantes del Toronto sEMG typing dataset (Achituve et al., 2025). No es un modelo de lenguaje ni un sistema de propósito general: es software de investigación con un rendimiento deliberadamente modesto, pensado para probar decodificadores de tecleo por EMG, readouts basados en modelos de lenguaje y capas de confianza dentro del ecosistema fidetype.

Su relevancia actual es metodológica: sirve como línea base reproducible y verificable (el cargador comprueba tamaño y SHA-256) para investigaciones sobre decodificación de tecleo con EMG, un área emergente dentro de las interfaces cuerpo-máquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1-D pequeña (código propio, runtime NumPy) |
| Parametros totales | No disponible (pesos de 634 098 bytes en `.npz`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 0,5 s centrada en cada pulsación (de -0,35 s a +0,35 s respecto al instante de la tecla) |
| Tipos de cuantizacion | No disponible (pesos en arrays NumPy, sin cuantización documentada) |
| Idiomas soportados | No aplica (salida: 27 clases, letras a-z y espacio) |
| Licencia | CC-BY-4.0 (atribución obligatoria) |
| Formato de pesos | NumPy `.npz` (sin pickle) |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional unidimensional pequeña implementada en código propio con runtime NumPy. El preprocesado lo realiza el lector de fidetype: filtro paso alto a 20 Hz, notch a 60 Hz y paso bajo a 450 Hz con fase cero, con normalización por canal dividiendo entre la desviación estándar mediana de la sesión. La entrada son 16 canales de sEMG de antebrazo a 1 kHz tras decimación, y el modelo procesa los 0,5 s centrales de la ventana de cada pulsación.

El entrenamiento usó el día 1 de los 19 participantes del Toronto sEMG typing dataset (Achituve et al., 2025; CC BY 4.0, Borealis doi:10.5683/SP3/KV65VI), con un 10 % de los ficheros del día 1 como validación y todas las pulsaciones del día 2 (14 929) como test. No hay datos sobre número de tokens, composición del dataset ni si se aplicó RLHF o DPO (no aplica en este dominio). El código del modelo es Apache-2.0; el código base del dataset (CC BY-SA 4.0) se consultó una vez para aprender la regla de alineación, pero ni el lector ni la red copian nada de él.

## Capacidades

- Clasificación de pulsaciones de teclado en 27 clases (letras a-z y espacio) a partir de sEMG de antebrazo de 16 canales.
- Salida de una trama de 27 puntuaciones de clase por cada pulsación.
- Decodificación de ficheros de sesión completos mediante `decode_file` (lectura de `Data/*.rhd`, `Keylogs.txt` y `LAG_TIMINGS.csv`).
- Lectura voraz (`text`) para producir texto a partir de las puntuaciones.
- Integración con el toolkit fidetype (cargador que verifica tamaño y SHA-256 del fichero de pesos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No es un decodificador en tiempo real: los instantes de tecla provienen de un keylogger.

## Casos de uso

- Investigación sobre decodificadores de tecleo por EMG: el modelo sirve como línea base reproducible sobre el Toronto sEMG typing dataset para comparar nuevas arquitecturas o preprocesados bajo las mismas condiciones de test (día 2, 14 929 pulsaciones).
- Evaluación de readouts basados en modelos de lenguaje: las puntuaciones por clase pueden alimentar un modelo de lenguaje que postprocese la secuencia de teclas y mida la mejora frente a la lectura voraz.
- Pruebas y demostraciones del toolkit fidetype: permite validar el cargador, el lector de ficheros de sesión y el pipeline de decodificación de extremo a extremo.
- Desarrollo de capas de confianza: sirve para calibrar guardas con `fidetype.trust.calibrate` que ofrecen opciones al usuario sin decidir por él.
- Estudios de transferencia entre participantes: al estar entrenado solo con los 19 participantes del dataset, permite cuantificar cuánta calibración adicional necesita una persona nueva o una posición de electrodos distinta.
- Docencia y divulgación en neurociencia computacional: ejemplo compacto (634 KB) y sin dependencias pesadas de un pipeline completo de sEMG a texto.

## Benchmarks y rendimiento

Resultados sobre el día 2 (19 participantes, 14 929 pulsaciones):

| Medida | Valor |
|---|---|
| Exactitud de tecla (27 clases) | 0,168 |
| Exactitud de letra | 0,249 |
| Exactitud de espacio | 0,010 |
| Azar (clase mayoritaria) | 0,338 |
| Azar (uniforme) | 0,037 |
| Control con etiquetas barajadas | 0,022 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los pesos ocupan 634 098 bytes (unos 0,6 MB) en arrays NumPy, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el runtime es NumPy y no requiere GPU.
- Cabe en cualquier GPU de consumo y también en CPU.
- Opciones de despliegue: el modelo se carga con la librería `fidetype` (versión 0.2 o superior) y `huggingface_hub`; los lectores de ficheros requieren `scipy` (`pip install "fidetype[data]"`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (clasificadores de tecleo por sEMG) con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Decodificador débil: acierta aproximadamente una tecla de cada seis en un día nuevo (0,168 de exactitud en 27 clases, por debajo del azar por clase mayoritaria de 0,338). Debe usarse con un modelo de lenguaje y una capa de confianza, nunca solo.
- Un único dataset y solo sus 19 participantes: una persona nueva o una posición de electrodos distinta requiere datos de calibración y reentrenamiento.
- Los instantes de tecla provienen del keylogger: no es un decodificador en tiempo real.
- Pulsaciones aisladas y pautadas: los datos son 5 espacios seguidos de 10 pulsaciones de una misma letra por grabación, no tecleo libre.
- No causal: los filtros son de fase cero sobre toda la grabación y la ventana termina 0,25 s después de la pulsación.
- Solo replay offline: no se ha probado con un usuario en vivo.
- No es un dispositivo médico: software de investigación sin garantía, no apto para diagnóstico, tratamiento ni decisiones clínicas o de seguridad.
- No debe usarse para teclear en nombre de una persona sin verificación por parte de esa persona.
- Licencia CC-BY-4.0 con atribución obligatoria: al compartir o usar los pesos debe incluirse la cita del dataset (Achituve, Beutel, Eby, Fetaya, Koivisto y Zariffa, Scientific Data 12, 440, 2025; doi:10.5683/SP3/KV65VI).
- Sesgos conocidos: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fidetype/toronto-semg-cnn
- Toolkit y documentación: https://github.com/zhangzibo/fidetype
- Licencias de los ficheros del modelo: `LICENSE-WEIGHTS.md` en el repositorio del toolkit
- Dataset Toronto sEMG typing: doi:10.5683/SP3/KV65VI (Borealis, CC BY 4.0)
- Artículo del dataset: Achituve, Beutel, Eby, Fetaya, Koivisto y Zariffa, Scientific Data 12, 440 (2025)
