# GanatullahKhaled/egypt-whisper-arabic-lora

## Resumen

Egypt Whisper Arabic es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `openai/whisper-small` de OpenAI, publicado por GanatullahKhaled. Su proposito es transcribir preguntas habladas en arabe, especificamente en el contexto de un chatbot RAG sobre patrimonio del antiguo Egipto (Egypt RAG Chatbot). No es un modelo completo, sino un conjunto de pesos delta que se acoplan al modelo base mediante la libreria PEFT.

El adaptador resuelve un problema acotado: permitir entrada de voz en arabe dentro del pipeline del chatbot, de modo que las preguntas dictadas por el usuario se conviertan en texto que alimenta la recuperacion y generacion. La transcripcion fuerza la decodificacion en arabe (`language="ar"`).

Es relevante como ejemplo de especializacion ligera: un adaptador LoRA que reutiliza un Whisper small (~244 M de parametros en el base) y anade un ajuste de bajo rango para un dominio concreto. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado es 0.0 GB; se trata, por tanto, de un artefacto experimental de un proyecto personal, sin evaluacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Whisper (encoder-decoder transformer) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base `openai/whisper-small` tiene ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper base usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | `other` (se aplican los terminos del modelo base Whisper) |
| Formato de pesos | `safetensors` (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `openai/whisper-small`, un modelo encoder-decoder de tipo transformer disenado para reconocimiento automatico del habla, que procesa audio en ventanas de 30 segundos y genera tokenes de texto. El ajuste se realiza con LoRA, una tecnica que congela los pesos del modelo base e inserta matrices de bajo rango entrenables, reduciendo de forma notable el numero de parametros actualizados y el coste de almacenamiento del adaptador.

No se dispone de informacion sobre el conjunto de datos de entrenamiento (numero de horas de audio, composicion, origen de las grabaciones), el regimen de optimizacion ni si se aplicaron tecnicas de regularizacion. La model card indica que el adaptador esta ajustado para el escenario de preguntas y respuestas del chatbot (preguntas habladas en arabe sobre patrimonio egipcio) y que la transcripcion fuerza la decodificacion en arabe. No se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Reconocimiento automatico del habla en arabe con decodificacion forzada en `ar`.
- Transcripcion de preguntas de voz para alimentar pipelines RAG.
- Integracion con el ecosistema PEFT: carga mediante `PeftModel` sobre el base `openai/whisper-small`.
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face (cosas como el base, no documentado explicitamente para el adaptador).
- No dispone de documentacion sobre soporte de tool calling, agentes, vision, audio adicionales ni modo de razonamiento.
- Capacidades multilingues no documentadas mas alla del arabe; el ajuste es monoidioma de facto.

## Casos de uso

- Entrada de voz en un chatbot RAG sobre patrimonio egipcio: el adaptador transcribe la pregunta hablada en arabe, el texto se usa para recuperar documentos y generar una respuesta. Es el caso de uso para el que se diseno.
- Asistente turistico en movil: permite a un visitante formular preguntas en arabe sin teclado; el modelo pequeno cabe en dispositivos modestos.
- Prototipado rapido de ASR en arabe: al ser un adaptador LoRA sobre Whisper small, el coste de computo y almacenamiento es bajo para experimentar.
- Integracion en pipelines de PEFT: util como referencia para cargar adaptadores LoRA de audio con el stack `transformers` + `peft`.
- Transcripcion de dominio restringido: preguntas de historia egipcia en audio, con supuesta mejor adecuacion que el base sin ajuste.
- Evaluacion de transferencia LoRA en ASR: sirve como caso practico para estudiar si un adaptador pequeno mejora en un dominio concreto frente al base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no existe una evaluacion publicada de word error rate (WER).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia, el base `openai/whisper-small` (~244 M de parametros) necesita aproximadamente 1-2 GB en FP16/FP32, y el adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: no documentadas. Por tamano, el base y el adaptador pueden ejecutarse en GPU consumer (GTX 1660, RTX 3060 6 GB, RTX 4090) y en GPU de datacenter (A100, H100) sin problemas de capacidad.
- Cabe en GPU consumer: si, por el tamano del base.
- Opciones de despliegue: PEFT + `transformers` (unico documentado en el repositorio). No consta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egypt Whisper Arabic (adaptador LoRA) | No disponible (base ~244 M) | Ventanas de 30 s (base) | Arabe | `other` | Hugging Face + GitHub del proyecto |
| `openai/whisper-small` | ~244 M | Ventanas de 30 s | Multilingue (~99 idiomas) | MIT (Whisper) | Hugging Face |
| `openai/whisper-base` | ~74 M | Ventanas de 30 s | Multilingue | MIT (Whisper) | Hugging Face |

Nota: la comparativa se limita al modelo base y su variante de tamano inferior; no se dispone de informacion sobre otros adaptadores arabes comparables en la busqueda realizada.

## Limitaciones y advertencias

- No existe evaluacion publicada de WER; el rendimiento real es desconocido.
- El adaptador esta ajustado exclusivamente al escenario de preguntas sobre patrimonio egipcio; el rendimiento en otros dominios de habla arabe no esta verificado.
- Repositorio sin descargas ni likes en el momento de la consulta; se trata de un artefacto experimental, no de un modelo en produccion.
- La licencia es `other`: hay que verificar los terminos del base `openai/whisper-small` antes de cualquier uso comercial.
- La decodificacion forzada en arabe limita la utilidad con habla en otros idiomas o con mezcla de codigos.
- No hay informacion sobre sesgos, datos de entrenamiento, riesgo de alucinacion en transcripcion, latencia ni compatibilidad con servidores de inferencia.
- El tamano declarado del repo es 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que el adaptador es muy pequeno; conviene verificar antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/GanatullahKhaled/egypt-whisper-arabic-lora
- Repositorio del proyecto: https://github.com/ganatullahkhaled/egypt-rag-chatbot
- Modelo base: https://huggingface.co/openai/whisper-small
