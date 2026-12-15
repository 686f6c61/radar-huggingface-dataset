# HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer

## Resumen

ACE Music v1 Flash LM Audio Tokenizer es un adaptador LoRA desarrollado por HoppouAI que convierte audio musical en la secuencia de tokens discretos que utiliza el modelo generativo ACE Music v1 Flash. A diferencia de su primer tokenizador (un modelo independiente que adivinaba los tokens de Flash), esta version parte del propio modelo de lenguaje de Flash con un LoRA acoplado, de modo que los tokens los produce el mismo modelo que despues los lee.

El adaptador se distribuye como dos ficheros safetensors (LoRA de 250 MB y proyector de 35 MB) y genera 25 tokens por segundo con IDs en el rango 0-32767, identico al vocabulario de Flash. El pipeline declarado es `feature-extraction` y el repositorio ocupa 0,3 GB en total.

Es relevante porque mejora de forma medible la fidelidad de la tokenizacion respecto a la primera version (25,3 % frente a 22,8 % de coincidencia exacta de tokens en un conjunto de 20 canciones reservadas) y permite reconstruir audio con mayor parecido perceptual al original. Su uso esta restringido a investigacion, aprendizaje y proyectos personales, sin uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 64 en todas las capas) sobre el modelo de lenguaje de ACE Music v1 Flash, mas un proyector latente-a-tokens |
| Parametros totales | No disponible (el adaptador LoRA pesa 250 MB y el proyector 35 MB; el modelo base no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las canciones de mas de 200 segundos se procesan en ventanas solapadas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la entrada es audio; estilo y letras son opcionales) |
| Licencia | ace-music-v1-flash-community-license (uso solo para investigacion, aprendizaje y proyectos personales; sin uso comercial) |
| Formato de pesos | safetensors (`flash-audiotok-lm-lora.safetensors`, `flash-audiotok-lm-projector.safetensors`); incluye `merge.py` para fusionar el LoRA en el modelo base |

## Arquitectura y entrenamiento

El sistema encadena tres componentes: primero, el codificador AceSpecEncoderV2 (de romananderson) transforma la cancion en latentes propios de Flash; despues, un proyector convierte esos latentes en filas legibles por el modelo de lenguaje; por ultimo, el LM de Flash, con el LoRA aplicado, recibe opcionalmente estilo y letras, procesa el audio y emite todos los tokens de la cancion en una sola pasada en lugar de token a token. Para pistas de mas de 200 segundos se emplean ventanas con solapamiento.

El entrenamiento se realizo en una unica H100 con un LoRA de rango 64 en todas las capas mas el proyector. Los datos fueron 4.950 canciones (108 horas) del corpus `scragnog/ace-music-flash-minted-corpus`, todas generadas por Flash y usando como objetivo los tokens que Flash escribio para ellas, mas 437 canciones propias de Flash (13,8 horas) que no se publicaran. La etapa 1 fue solo audio, 2.000 pasos (~30 minutos); la etapa 2 anadio estilo y letras al prompt y ventanas mas largas, 2.000 pasos (~47 minutos). Aunque el registro llega a 4.000 pasos, pasado el paso 2.000 solo mejoraba en las canciones propias de Flash y empeoraba ligeramente en las del corpus, por lo que se libera el checkpoint de 2.000.

Un detalle tecnico critico: el adaptador se entreno con las capas intermedias de Flash en bucle doble, por lo que es necesario definir `ACEMUSIC_LOOP_DEPTH=2` antes de cargar el modelo si se usa de forma independiente, con independencia de la profundidad de generacion elegida.

## Capacidades

- Tokenizacion de audio musical a secuencias discretas de 25 tokens por segundo con IDs 0-32767, compatibles con el vocabulario de ACE Music v1 Flash.
- Aceptacion opcional de estilo (caption) y letras como condicionamiento del prompt, lo que mejora la precision de la tokenizacion.
- Procesamiento de canciones largas mediante ventanas solapadas (mas de 200 segundos).
- Generacion de todos los tokens de una pista en una unica pasada, no autoregresiva token a token.
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de reconstruccion o referencia en Flash.
- Fusion del LoRA en el modelo base mediante `merge.py` para obtener un unico fichero de modelo (el proyector sigue siendo necesario).
- No se declaran capacidades de tool calling, agentes, vision ni audio a texto.

## Casos de uso

- Reconstruccion y referencia musical en Flash: tokenizar una cancion y volver a renderizarla con Flash usando la misma semilla y ajustes permite comparar fidelidad respecto al audio original; el autor documenta que el resultado suena mas cerca que con el tokenizador anterior.
- Investigacion sobre tokenizacion de audio musical: sirve como caso de estudio de adaptacion LoRA de un LM generativo a una tarea de extraccion de caracteristicas discretas, con scripts y registros de entrenamiento incluidos en el repositorio.
- Experimentos de condicionamiento por estilo y letras: al aceptar caption y letras opcionales, permite estudiar como la informacion textual influye en la precision de los tokens (25,3 % frente a 23,6 % en audio solo sobre las 20 canciones reservadas).
- Prototipado de pipelines de musica generativa: integrable en flujos que necesiten convertir audio de referencia en tokens antes de pasarlos a un modelo generativo, con un coste de VRAM bajo (funciona en una tarjeta de 12 GB).
- Aprendizaje y docencia: el repositorio incluye `flash_tokenize.py`, `merge.py`, scripts de entrenamiento y ambos registros, lo que facilita reproducir y explicar el proceso completo.
- Procesamiento por lotes en ventanas para pistas largas: util para tokenizar albumes o sesiones extensas mediante el esquema de ventanas solapadas.
- Evaluacion comparativa de tokenizadores: los conjuntos reservados (20 canciones propias y 50 del corpus) permiten medir coincidencia de tokens frente a otras propuestas.

## Benchmarks y rendimiento

Proporcion de tokens identicos a los escritos por Flash (mayor es mejor), segun la model card:

| Tokenizador | 20 canciones propias reservadas | 50 canciones reservadas del corpus |
|---|---|---|
| Primer tokenizador | 22,8 % | 21,5 % |
| Este, solo audio | 23,6 % | 27,4 % |
| Este, con estilo y letras | 25,3 % | 28,8 % |

El autor advierte que esta metrica subestima la mejora real, porque muchos tokens distintos renderizan a un sonido casi identico y la diferencia perceptual es mayor que la cifra de coincidencia.

## Requisitos de hardware

- VRAM: el autor indica que funciona en una tarjeta de 12 GB; el modelo de lenguaje y el codificador se cargan uno despues del otro.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento se hizo en una H100, pero la inferencia cabe en GPU de consumo con 12 GB.
- Cabe en GPU de consumo: si, con 12 GB de VRAM segun la model card.
- Despliegue: el flujo oficial usa el paquete `acemusic[pytorch]` desde `git+https://github.com/ACE-Music/ACE-Music-V1-Flash`, el codificador `romananderson/ACE-Music-V1-Flash-utils` y el script `flash_tokenize.py`; `causal-conv1d` acelera la ejecucion pero no es obligatorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se conoce la tasa de 25 tokens por segundo de audio producida.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del adaptador | Coincidencia de tokens (20 propias / 50 corpus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE Music v1 Flash LM Audio Tokenizer (este) | LoRA sobre LM + proyector | 250 MB + 35 MB | 25,3 % / 28,8 % | ace-music-v1-flash-community-license (no comercial) | Hugging Face, HoppouAI |
| ACE Music v1 Flash Audio Tokenizer (primer tokenizador) | Modelo independiente | No disponible | 22,8 % / 21,5 % | No disponible en la informacion | Hugging Face, HoppouAI |
| Otros tokenizadores de audio musical | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es el tokenizador nativo de Flash: se ha aprendido a partir de canciones generadas por Flash, por lo que la coincidencia con los tokens reales es parcial.
- Todas las canciones de entrenamiento fueron generadas por Flash; las grabaciones reales quedan mas lejos de la distribucion vista.
- Requiere `ACEMUSIC_LOOP_DEPTH=2` antes de cargar el modelo si se usa de forma independiente, porque se entreno con las capas intermedias en bucle doble.
- Estilo y letras son opcionales, pero el rendimiento mejora cuando se proporcionan.
- Restriccion de licencia: uso solo para investigacion, aprendizaje y proyectos personales; el uso comercial esta prohibido.
- Es un modelo comunitario independiente, no afiliado ni respaldado por ACE Music.
- Depende de componentes externos: el codificador AceSpecEncoderV2 de romananderson y la carpeta `lm` de ACE Music v1 Flash.
- No se han publicado datos sobre sesgos, alucinacion, idiomas soportados ni cuantizaciones disponibles.
- El autor no publicara las 437 canciones propias usadas en el entrenamiento, lo que limita la reproduccion exacta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Primer tokenizador: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Codificador AceSpecEncoderV2: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- Corpus de entrenamiento: https://huggingface.co/datasets/scragnog/ace-music-flash-minted-corpus
- Codigo oficial de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Muestras de audio: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer/resolve/main/samples/building-contraptions-lm-tokenizer.mp3 y https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer/resolve/main/samples/white-wedding-lm-tokenizer.mp3
