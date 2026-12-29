# Mateenkhan1122/alif-urdu-07-100m

## Resumen

MSSE-100M-Urdu-7 es un modelo de generacion de texto en urdu de la familia MSSE (Multi-scale Sparse Expert), desarrollado desde cero por Abdul Mateen. Se trata de un modelo base causal de tipo Mixture-of-Experts (MoE) con 98.550.272 parametros totales y aproximadamente 61 millones activos por token, entrenado sobre unos 625 millones de tokens con el tokenizador MSSE-Tokenizer de vocabulario 48.000.

El modelo combina atencion multi-escala (ventana deslizante local de 4096 tokens en la mayoria de capas y atencion global en las capas 3, 7 y 11) con expertos dispersos: un experto compartido siempre activo y seis expertos enrutados de los que se seleccionan los dos mejores por token. Su relevancia radica en ser una pieza pequena y abierta para investigacion sobre arquitecturas MoE eficientes en un idioma de bajos recursos como el urdu, publicada bajo licencia CC-BY-4.0.

Es un modelo preentrenado sin ajuste por instrucciones ni alineacion de seguridad, con una longitud de secuencia entrenada de 2048 tokens (configuracion maxima de 8192 no entrenada). Su perdida reportada es aproximada, entre 2 y 3, sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso y atencion multi-escala (GQA) |
| Parametros totales | 98.550.272 |
| Parametros activos | Aproximadamente 61 millones por token |
| Longitud de contexto | 2048 tokens entrenados; 8192 configurados (no entrenado mas alla de 2048) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Urdu (ur) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo tiene 12 capas y dimension oculta de 512. La atencion usa 8 cabezas de consulta y 2 cabezas clave-valor (grouped-query attention). Las capas locales emplean una ventana deslizante de 4096 tokens y las capas 3, 7 y 11 usan atencion global. Cada capa incluye un experto compartido y seis expertos enrutados con seleccion top-2 por token; el bloque de experto es SwiGLU con tamano intermedio 512. El enrutador se entrena con una perdida auxiliar de balanceo de carga con coeficiente 0,01. Se usan RMSNorm en configuracion pre-norm, embeddings posicionales rotatorios con theta 500.000, embeddings de entrada y salida compartidos (tied) y capas lineales sin sesgo. El desglose de parametros es: 66.060.288 en expertos, 24.576.000 en el embedding compartido, 7.864.320 en atencion, 36.864 en enrutadores y 12.800 en normalizacion.

El entrenamiento emplea AdamW con betas (0,9, 0,95), tasa de aprendizaje maxima de 6e-4 con calentamiento de 200 pasos y decaimiento coseno hasta el 10 % del maximo, weight decay de 0,1, recorte de gradiente de 1,0 y 131.072 tokens por paso de optimizador durante unas 4.769 iteraciones previstas, con precision mixta (bfloat16 o float16) y semilla 1234. Los datos provienen del dataset MSSE-Dataset-Urdu: cada documento se tokeniza, se cierra con el token `</s>` y se empaqueta en secuencias de longitud fija. No se aplica RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en urdu como modelo base de completado.
- Modelado de lenguaje puro: continuacion de prefijos y prediccion de siguiente token.
- Capacidad multilingue limitada al urdu; se esperan resultados debiles fuera de ese idioma.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision, audio ni capacidades multimodales.

## Casos de uso

- Investigacion sobre MoE de pequeno tamano: el modelo permite estudiar el comportamiento de enrutadores top-2 con expertos compartidos y perdidas de balanceo en un presupuesto de entrenamiento de 625 millones de tokens.
- Experimentos educativos de preentrenamiento: su tamano (0,2 GB en el repositorio) y codigo propio (`model.py`) lo hacen util para reproducir el pipeline completo en un entorno academico.
- Punto de partida para fine-tuning en urdu: al ser un modelo base, puede ajustarse posteriormente a tareas concretas (clasificacion, completado de texto, generacion de titulares) partiendo de pesos preentrenados.
- Generacion de continuaciones de texto en urdu para prototipos: con una ventana entrenada de 2048 tokens, puede completar parrafos o frases cortas en tareas de demostracion.
- Estudio de arquitecturas de atencion multi-escala: la combinacion de ventana local de 4096 y capas globales en posiciones concretas (3, 7, 11) facilita analisis comparativos frente a atencion completamente global.
- Pruebas de tokenizacion especifica para urdu: el modelo esta acompasado al tokenizador MSSE-Tokenizer de 48.000 entradas, lo que permite evaluar el impacto del vocabulario en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta una perdida aproximada de 2 a 3 como unica referencia, sin evaluaciones independientes de precision o utilidad.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,2 GB para los pesos mas el coste de activaciones y cache KV; el modelo cabe holgadamente en cualquier GPU.
- GPU recomendadas: no requiere GPU de gama alta; funciona en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU para inferencia de baja demanda.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM disponible.
- Opciones de despliegue: la model card indica que el modelo usa su propio codigo (`model.py`) y que `AutoModelForCausalLM` no lo carga; se recomienda usar el script de PyTorch con `safetensors` y `tokenizers`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MSSE-100M-Urdu-7 | 98,55 M (MoE, ~61 M activos) | 2048 entrenados (8192 configurados) | Perdida ~2-3; sin benchmarks | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-1 a 6 | 98,55 M (misma familia) | 2048 entrenados | Perdida ~2-3; sin benchmarks | CC-BY-4.0 | Hugging Face |
| MSSE-100M-Urdu-8 | 98,55 M (misma familia) | 2048 entrenados | Sin benchmarks publicados | CC-BY-4.0 | Hugging Face |
| Otros modelos MoE en urdu de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base pequeno: puede generar texto falso, repetitivo o incoherente.
- No sigue instrucciones: carece de ajuste por instrucciones y de alineacion de seguridad.
- Puede reflejar sesgos, errores o contenido ofensivo presentes en los datos de entrenamiento.
- Entrenado para un unico idioma (urdu); se esperan resultados debiles en otros idiomas.
- Contexto efectivo limitado a 2048 tokens aunque la configuracion indique 8192, porque no se entreno mas alla de 2048.
- La perdida reportada es una cifra aproximada del autor y no mide utilidad ni precision.
- Fuera de alcance: decisiones medicas, legales, financieras o de seguridad, y cualquier uso donde un error pueda causar dano.
- No se ofrece soporte de cuantizacion documentado ni integracion con ecosistemas de despliegue estandar (vLLM, llama.cpp, Ollama, TGI).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero las solicitudes de uso responsable del autor no anaden condiciones a la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mateenkhan1122/alif-urdu-07-100m
- Tokenizador MSSE-Tokenizer: https://huggingface.co/mateenkhan1122/MSSE-Tokenizer
- Dataset MSSE-Dataset-Urdu: https://huggingface.co/datasets/mateenkhan1122/MSSE-Dataset-Urdu
- MSSE-100M-Urdu-1: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-1
- MSSE-100M-Urdu-2: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-2
- MSSE-100M-Urdu-3: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-3
- MSSE-100M-Urdu-4: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-4
- MSSE-100M-Urdu-5: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-5
- MSSE-100M-Urdu-6: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-6
- MSSE-100M-Urdu-7: https://huggingface.co/mateenkhan1122/MSSE-100M-Urdu-7
