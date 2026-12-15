# atorsvn/Sophia-Supra-Lip

## Resumen

Sophia-Supra-Lip es un modelo de sincronizacion labial (lip-sync) de un solo sujeto, denominado SophiaTinyNet, desarrollado por el usuario atorsvn. Se trata de una red neuronal destilada a partir de Wav2Lip (Prajwal et al., ACM Multimedia 2020) que compone movimiento de boca guiado por voz sobre el retrato de un personaje llamado Sophia, con ejecucion completamente offline. El modelo esta orientado a la generacion de imagen a imagen y se distribuye en formatos ONNX y Core ML, disenados para ejecutarse en navegador (WASM) y en el Apple Neural Engine (ANE).

El modelo destaca por su tamano extremadamente reducido: el artefacto ONNX principal ocupa unos 661 KB, y las variantes Core ML en FP16 e INT8 pesan aproximadamente 388 KB y 252 KB respectivamente. Existe ademas una variante de 128 px de resolucion. Por su huella minima y su empaquetado para ANE y WASM, esta pensado para aplicaciones ligeras de escritorio o web que necesiten animar un unico rostro sin depender de servicios en la nube.

No se dispone de informacion sobre idiomas soportados, datos de entrenamiento detallados, benchmarks publicados ni regimen de licencia distinto de la licencia Apache 2.0 declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal destilada de Wav2Lip (SophiaTinyNet); detalles internos no disponibles |
| Parametros totales | No disponible (tamano ONNX ~661 KB, Core ML FP16 ~388 KB, Core ML INT8 ~252 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 e INT8 (variantes Core ML); ONNX sin cuantizacion declarada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, PyTorch (.pt), Core ML (.mlpackage) |

## Arquitectura y entrenamiento

SophiaTinyNet es un modelo de generacion de video/imagen de sincronizacion labial destilado del modelo profesor Wav2Lip, presentado en el articulo "A Lip Sync Expert Is All You Need for Speech to Lip Generation In The Wild" (Prajwal et al., ACM Multimedia 2020). El modelo toma como entradas un espectrograma mel (`mel`, forma (1,1,80,16) en ONNX; (8,1,80,16) en Core ML con batch 8) y una region facial (`face`, forma (1,6,96,96) en ONNX; (8,6,96,96) en Core ML), y produce una prediccion de la region facial animada (`prediction`, forma (1,3,96,96) en ONNX; (8,3,96,96) en Core ML). La entrada facial combina mascara y referencia normalizadas entre 0 y 1, y la salida Core ML se expresa en orden de canales BGR en el rango [0,1].

La destilacion y el empaquetado fueron realizados por atorsvn. No se han publicado detalles sobre el numero de tokens, la composicion del dataset de destilacion, ni sobre el uso de tecnicas de ajuste como RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional mas alla de la propia destilacion y la conversion a formatos ligeros (ONNX para WASM y Core ML para ANE). Existe una variante de 128 px de resolucion ademas de la variante principal de 96 px.

## Capacidades

- Sincronizacion labial de un unico sujeto (Sophia) a partir de audio representado como espectrograma mel.
- Generacion de imagen a imagen: compone movimiento de boca sobre un retrato fijo.
- Ejecucion completamente offline, sin dependencia de servicios en la nube.
- Ejecucion en navegador mediante ONNX y WebAssembly (WASM).
- Ejecucion acelerada en Apple Neural Engine mediante Core ML (variantes FP16 e INT8, batch 8).
- Variante de mayor resolucion (128 px) disponible en PyTorch y Core ML.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Animacion de avatar en aplicaciones web: el modelo ONNX de 661 KB puede integrarse en un entorno webxdc o Space y ejecutarse en el navegador via WASM para animar el retrato de Sophia con audio del usuario, sin enviar datos a un servidor.
- Aplicaciones de escritorio en macOS: las variantes Core ML FP16 e INT8 aprovechan el Apple Neural Engine con batch 8, lo que permite procesar varios fotogramas por pasada en un Mac mini con latencia baja.
- Asistentes personales offline: un asistente local puede mostrar un avatar animado que sincroniza la boca con la voz sintetizada o grabada, manteniendo toda la informacion en el dispositivo.
- Demos educativas de destilacion de modelos: el modelo sirve como ejemplo practico de destilacion de Wav2Lip a un artefacto de menos de 1 MB y de conversion a ONNX y Core ML.
- Prototipado de videojuegos o experiencias interactivas: al ser un modelo de un solo sujeto y muy ligero, encaja en escenas donde solo se necesita animar un personaje concreto con bajo coste computacional.
- Integracion en pipelines de generacion de video corto: combinado con un sintetizador de voz, permite producir clips talking-head de Sophia de forma local para pruebas o contenidos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos (661 KB ONNX, 388 KB FP16, 252 KB INT8) el consumo de memoria es muy reducido y cabe en cualquier dispositivo con unos pocos MB libres.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo esta optimizado para Apple Neural Engine (ANE) en macOS y para CPU/navegador via WASM.
- Cabe en GPU consumer: si, por su huella minima; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (navegador/WASM), Core ML (ANE, batch 8), PyTorch para la variante de 128 px.
- Latencia y throughput estimados: no disponibles. La model card indica que la variante INT8 se prefiere en Mac mini por "verse mejor", pero no aporta cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sophia-Supra-Lip (SophiaTinyNet) | ~661 KB ONNX; ~388 KB FP16; ~252 KB INT8 | 96 px (y variante 128 px) | Apache 2.0 | Hugging Face (atorsvn/Sophia-Supra-Lip) |
| Wav2Lip (profesor) | No disponible en la informacion | No disponible | No disponible en la informacion | Referenciado como profesor en la model card |
| Otras alternativas de lip-sync | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de un solo sujeto: esta disenado especificamente para el retrato de Sophia; no se declara capacidad de generalizacion a otras caras.
- Resolucion limitada: la variante principal trabaja a 96 px y existe una de 128 px; no se indica soporte para resoluciones mayores.
- Sin datos de benchmarks ni metricas de calidad publicadas, por lo que no es posible evaluar su fidelidad frente al profesor Wav2Lip.
- No se declaran idiomas soportados ni evaluacion multilingue; el rendimiento con distintos idiomas o acentos es desconocido.
- Riesgo de artefactos en la region facial generada inherente a los modelos de lip-sync destilados; no se documentan mitigaciones.
- Licencia Apache 2.0 declarada en el repositorio; conviene verificar las obligaciones derivadas del modelo profesor Wav2Lip, cuya licencia no se detalla en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- El campo de idiomas aparece como "no disponible" y el tamano del repo es 0.0 GB, lo que sugiere que los artefactos podrian no estar subidos o la metadata estar incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/atorsvn/Sophia-Supra-Lip
- Articulo de referencia del modelo profesor Wav2Lip: Prajwal et al., "A Lip Sync Expert Is All You Need for Speech to Lip Generation In The Wild", ACM Multimedia 2020 (enlace no disponible en la informacion proporcionada).
