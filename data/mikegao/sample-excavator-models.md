# mikegao/sample-excavator-models

## Resumen

`mikegao/sample-excavator-models` es un repositorio de artefactos de exportación del modelo de separación de fuentes musicales **Demucs v4 "htdemucs"** de Meta Platforms, Inc. (Alexandre Défossez y Simon Rouard). No es un modelo nuevo: contiene los ficheros derivados que el plug-in de audio SAMPLE EXCAVATOR descarga la primera vez que el usuario solicita separar un tema en sus cuatro pistas (drums, bass, other, vocals). El autor del repositorio, `mikegao`, empaqueta únicamente la red comprendida entre la STFT y la STFT inversa; el plug-in se encarga de las transformadas y del procesado por bloques solapados.

El repositorio incluye dos formatos de exportación: un grafo ONNX (opset 17, fp32) para Windows con ONNX Runtime, y un Core ML ML Program compilado (fp16) para macOS 13 o superior. Según la model card, ambos se han validado contra la implementación de referencia en PyTorch con un SNR de 75–97 dB (ONNX) y 43–63 dB (Core ML) por salida. El tamaño total del repositorio es de 0,3 GB y la licencia es MIT, heredada de Demucs.

Su relevancia radica en que permite ejecutar separación de fuentes con calidad Demucs en aplicaciones de escritorio sin depender de Python ni de PyTorch en tiempo de ejecución, lo que reduce la huella de despliegue y simplifica la integración en DAWs y plug-ins de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Demucs v4 htdemucs (híbrido transformer + dominio de la frecuencia, red entre STFT e iSTFT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp32 (ONNX), fp16 (Core ML) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) y Core ML ML Program compilado (`.mlmodelc.zip`) |

## Arquitectura y entrenamiento

El modelo subyacente es **htdemucs**, la variante híbrida de Demucs v4 publicada por Meta. Combina un encoder-decoder en el dominio temporal con atención tipo transformer sobre representaciones espectrales, operando sobre la señal entre la STFT y su inversa. El repositorio no exporta las transformadas ni la lógica de troceado con solapamiento: el plug-in aplica el modelo con `apply_model(shifts=0, overlap=0.25)`, tal como indica la model card.

Los ficheros se generaron con `models/export_htdemucs.py` del repositorio del plug-in, usando torch 2.7.0, coremltools 9.0 y demucs 4.1.0. No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo etapas de ajuste fino o RLHF; esos datos pertenecen al modelo original `facebook/htdemucs` y no se reproducen aquí.

## Capacidades

- Separación de audio musical en cuatro pistas: batería, bajo, otros instrumentos y voz.
- Inferencia en dos backends nativos: ONNX Runtime (Windows) y Core ML (macOS 13+).
- Ejecución local sin dependencias de Python ni PyTorch en tiempo de ejecución.
- Procesado por bloques solapados (`overlap=0.25`) gestionado por la aplicación anfitriona.
- Verificación de integridad mediante SHA-256 de cada fichero antes de su uso.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio, no de lenguaje.

## Casos de uso

- **Plug-ins de DAW para separación de pistas**: el caso principal. SAMPLE EXCAVATOR descarga estos ficheros la primera vez que el usuario pide stems y ejecuta la inferencia en local con ONNX Runtime o Core ML, evitando instalar PyTorch en la máquina del músico.
- **Karaoke y eliminación de voz**: extraer la pista `vocals` para generar versiones instrumentales o bases para karaoke en aplicaciones de escritorio, con la ventaja de que el modelo corre íntegramente en el equipo del usuario.
- **Remezcla y producción musical**: aislar `drums`, `bass` u `other` para reequilibrar mezclas, aplicar procesado independiente por pista o crear samples a partir de un tema existente.
- **Aplicaciones de escritorio multiplataforma**: el repositorio ofrece un grafo ONNX para Windows y un ML Program compilado para macOS 13+, lo que permite cubrir ambas plataformas con un único origen de pesos y sin servidor.
- **Procesado por lotes en estaciones de trabajo de audio**: al ser un modelo local de 0,3 GB, se puede integrar en pipelines que procesen una biblioteca musical completa sin coste por inferencia ni dependencia de servicios en la nube.
- **Prototipado de herramientas de análisis musical**: usar las pistas separadas como entrada de etapas posteriores (transcripción, detección de tempo, extracción de características) en un flujo totalmente offline.

## Benchmarks y rendimiento

| Metrica | ONNX (fp32) | Core ML (fp16) |
|---|---|---|
| SNR por salida frente a PyTorch | 75–97 dB | 43–63 dB |
| Backend | ONNX Runtime, opset 17 | Core ML ML Program compilado |
| Plataforma | Windows | macOS 13+ |

No se han publicado resultados de benchmarks de calidad de separación (SDR, SIR, SAR) en la información disponible. Los únicos datos numéricos son las cifras de SNR de la exportación frente a la implementación de referencia en PyTorch, recogidas en `htdemucs/check.json`.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. El repositorio pesa 0,3 GB en disco, pero no se detalla el consumo de memoria en inferencia.
- **GPU recomendadas**: no disponible. El modelo se distribuye para ejecución con ONNX Runtime (Windows) y Core ML (macOS 13+), sin especificar aceleradores concretos.
- **Compatibilidad con GPU de consumo**: no disponible. Al ser un modelo de audio de tamaño reducido, es plausible que funcione en equipos de consumo, pero la información no lo confirma.
- **Opciones de despliegue**: ONNX Runtime y Core ML, integrados en el plug-in SAMPLE EXCAVATOR. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mikegao/sample-excavator-models` (export de htdemucs) | Separación de fuentes (ONNX + Core ML) | no disponible | no aplica | MIT | Hugging Face |
| `facebook/htdemucs` (Demucs v4) | Separación de fuentes (PyTorch) | no disponible | no aplica | MIT | GitHub de Demucs |
| Otras variantes de Demucs (v3, mdx_extra) | Separación de fuentes (PyTorch) | no disponible | no aplica | MIT | GitHub de Demucs |

La comparativa se limita al ecosistema Demucs porque la información disponible no incluye otros modelos de separación de fuentes. La diferencia clave de este repositorio frente a `facebook/htdemucs` es el formato: exportaciones ONNX y Core ML listas para integrar en aplicaciones nativas, en lugar de pesos PyTorch.

## Limitaciones y advertencias

- **No es un modelo independiente**: solo contiene la red entre STFT e iSTFT. Requiere que la aplicación anfitriona implemente las transformadas y el troceado con `overlap=0.25`; usarlo de forma aislada produce resultados incorrectos.
- **Precisión reducida en Core ML**: el SNR frente a PyTorch baja a 43–63 dB en la versión fp16, frente a 75–97 dB del ONNX fp32. Para usos sensibles a la fidelidad conviene preferir el grafo ONNX.
- **Dependencia de plataforma**: el ONNX está pensado para Windows y el Core ML para macOS 13+; no se documenta soporte para Linux ni para otras versiones de macOS.
- **Sin datos de entrenamiento ni de evaluación de calidad**: no se publican métricas SDR/SIR/SAR ni detalles del dataset, por lo que la calidad de separación debe asumirse heredada de `facebook/htdemucs`.
- **Licencia MIT**: permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright de Meta Platforms, Inc. y affiliates.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso en producción ni de mantenimiento continuado más allá de la fecha de actualización registrada.
- **Sin soporte de texto, visión ni agentes**: cualquier uso fuera de la separación de audio musical queda fuera del alcance del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikegao/sample-excavator-models
- Modelo base en Hugging Face: https://huggingface.co/facebook/htdemucs
- Repositorio de Demucs en GitHub: https://github.com/facebookresearch/demucs
