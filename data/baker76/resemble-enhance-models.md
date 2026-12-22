# baker76/resemble-enhance-models

## Resumen

baker76/resemble-enhance-models es un repositorio de conversiones a ONNX de los pesos de Resemble Enhance, un sistema de mejora de voz (eliminacion de ruido y restauracion de audio) desarrollado originalmente por Resemble AI. El repositorio no entrena ni ajusta ningun modelo: se limita a exportar el checkpoint `enhancer_stage2` de ResembleAI/resemble-enhance a formato ONNX en float32, de modo que pueda ejecutarse con ONNX Runtime en CPU, CUDA o WebGPU sin dependencias de Python.

El objetivo es habilitar el uso de Resemble Enhance desde herramientas nativas, en concreto la libreria y CLI en C++ del autor (benbaker76/resemble-enhance), que denoisa voz y repara grabaciones con ancho de banda limitado, distorsionadas o apagadas a 44,1 kHz. La relevancia practica esta en la portabilidad: los cinco grafos ONNX suman unos 1,4 GB y permiten integrar la mejora de audio en aplicaciones de escritorio o servidores sin el stack de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: UNet sobre magnitud y fase STFT (denoiser), IRMAE (encoder/decoder) y modelo de flow matching condicional (CFM) para la restauracion, mas vocoder UnivNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 (el checkpoint original estaba en float16) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (float32) y model.json con ajustes y constantes de audio (formato 2) |

## Arquitectura y entrenamiento

El sistema combina varias etapas. La eliminacion de ruido usa un UNet que opera sobre magnitud y fase de la STFT (`denoiser.onnx`, 43 MB). La restauracion usa un IRMAE cuyo encoder convierte el espectrograma mel en un espacio latente (`encoder.onnx`, 204 MB), un modelo de flow matching condicional que predice el campo de velocidad (`cfm.onnx`, 276 MB) y un decoder que transforma el latente en caracteristicas de vocoder (`decoder.onnx`, 203 MB). El vocoder final es UnivNet (`univnet.onnx`, 694 MB), con componentes heredados de LVCNet, BigVGAN y activaciones alias-free de alias-free-torch.

No hubo entrenamiento ni fine-tuning por parte de baker76: los pesos son la exportacion del checkpoint `enhancer_stage2` de Resemble AI mediante `tools/export_onnx.py`. El autor indica que la salida del pipeline ONNX queda dentro de 100 dB SNR en denoising y 65 dB SNR en enhancement respecto al PyTorch original para la misma entrada y ruido, diferencias atribuibles al redondeo en coma flotante. La conversion a float32 evita perdida frente al checkpoint original en float16. No se documentan en la informacion disponible los datos de entrenamiento originales, el numero de tokens ni si se empleo RLHF o DPO.

## Capacidades

- Eliminacion de ruido en voz a 44,1 kHz.
- Restauracion de grabaciones con ancho de banda limitado, distorsionadas o apagadas.
- Ejecucion sobre ONNX Runtime en CPU, CUDA o WebGPU sin Python.
- Uso modular: el denoising requiere solo `denoiser.onnx` y `model.json`.
- Integracion como libreria C++ o como CLI (`resemble-enhance noisy.mp3 clean.wav`).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Limpieza de grabaciones de podcast y entrevistas: aplicar el denoiser sobre ficheros con ruido de fondo para obtener voz mas limpia antes de la mezcla final, con la ventaja de ejecutarse en CPU sin Python.
- Restauracion de archivo historico: recuperar grabaciones telefonicas o de cinta con ancho de banda reducido mediante el pipeline completo (encoder, CFM, decoder y UnivNet) a 44,1 kHz.
- Preprocesado para ASR: reducir ruido en audio de entrada antes de pasarlo a un sistema de reconocimiento de voz, mejorando la relacion senal-ruido sin depender de un stack de Python.
- Herramientas de escritorio nativas: incorporar la libreria C++ en editores de audio o utilidades de linea de comandos que necesiten mejora de voz sin empaquetar PyTorch.
- Procesado en navegador o cliente ligero: usar el backend WebGPU de ONNX Runtime para denoising en el propio dispositivo, evitando enviar audio a un servidor.
- Pipelines de postproduccion en servidor: desplegar los grafos ONNX con ONNX Runtime y CUDA para procesar lotes de audio en un servicio interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la fidelidad frente al PyTorch original: dentro de 100 dB SNR en denoising y 65 dB SNR en enhancement para la misma entrada y ruido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el pipeline completo suma unos 1,4 GB de pesos en float32, el denoiser aislado unos 43 MB.
- GPU recomendadas: no disponibles; el autor indica soporte de ONNX Runtime con CUDA y WebGPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los grafos, aunque no se documentan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU), CLI y libreria C++ de benbaker76/resemble-enhance. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| baker76/resemble-enhance-models | Mejora de voz (denoise + restauracion) | ONNX float32 | MIT | Exportacion del checkpoint de Resemble AI; ejecucion sin Python |
| ResembleAI/resemble-enhance | Mejora de voz (modelo original) | PyTorch (checkpoint float16) | MIT | Modelo base; requiere stack de Python |
| Otros sistemas de denoising (p. ej. Demucs, DeepFilterNet) | Denoising / separacion | Variable | Variable | No disponibles en la informacion proporcionada para comparacion detallada |

## Limitaciones y advertencias

- No es un modelo entrenado por baker76; cualquier limitacion del checkpoint original de Resemble AI se hereda.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de voz.
- Riesgo de artefactos o sobre-suavizado en audio muy degradado; el propio autor cuantifica la diferencia respecto a PyTorch en terminos de SNR, pero no se aportan metricas perceptuales.
- La licencia MIT permite uso comercial, pero conviene verificar las dependencias heredadas (LVCNet, BigVGAN, alias-free-torch con Apache-2.0).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion.
- Los pesos en float32 ocupan mas espacio que el checkpoint original en float16.
- No apto para tareas de texto, vision ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baker76/resemble-enhance-models
- Modelo base: https://huggingface.co/ResembleAI/resemble-enhance
- Repositorio original de Resemble Enhance: https://github.com/resemble-ai/resemble-enhance
- Herramienta C++ del autor: https://github.com/benbaker76/resemble-enhance
