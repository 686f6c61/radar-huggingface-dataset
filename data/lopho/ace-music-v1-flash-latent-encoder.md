# lopho/ACE-Music-v1-Flash-Latent-Encoder

## Resumen

ACE Music v1 Flash Latent Encoder es un modelo derivado de ACE Music v1 Flash, publicado por el usuario lopho en Hugging Face, que resuelve un problema concreto: el sistema ACE Music v1 Flash incluye un decoder (y un DiT) pero no un encoder, por lo que no existe forma oficial de introducir una cancion real en el espacio latente en el que trabaja su DiT. Este modelo actua como traductor entre el espacio latente del VAE de YuE2 y el espacio latente que consume el decoder de Flash.

Tecnicamente es una red convolucional de 43 millones de parametros (fichero `flash-latent-translator-v1.safetensors`, 171 MB) que convierte latentes de 64 canales a 25 frames por segundo procedentes del encoder VAE de YuE2 en latentes de 128 canales a 25 frames por segundo compatibles con Flash. No es un modelo generativo ni un LLM: es un modulo de extraccion de caracteristicas (pipeline `feature-extraction`) pensado para integrarse en un pipeline de audio musical.

Su relevancia es acotada pero util: permite continuar canciones reales dentro de ACE Music v1 Flash, llevando el sonido original al espacio latente del DiT. Se trata de un experimento temprano, con calidad limitada y licencia de solo investigacion y uso personal, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional traductora de latentes (encoder VAE YuE2 -> latente Flash) |
| Parametros totales | 43 millones (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa audio en tramos de 40 s con solape) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | ACE Music v1 Flash Community License (solo investigacion, aprendizaje y proyectos personales; sin uso comercial) |
| Formato de pesos | safetensors (`flash-latent-translator-v1.safetensors`, 171 MB) |

## Arquitectura y entrenamiento

El modelo encadena dos componentes: primero el encoder del VAE de YuE2 (externo, con licencia CC BY-NC 4.0, que se descarga automaticamente) convierte audio de 48 kHz en latentes de 64 canales a 25 frames por segundo; despues, una red convolucional de 43 millones de parametros traduce esos latentes, frame a frame, a 128 canales en el espacio de Flash. Como ambos VAE operan a 25 frames por segundo sobre audio de 48 kHz, los frames se alinean uno a uno sin reescalado temporal. El decoder de Flash (o su DiT) puede entonces consumir ese latente.

El entrenamiento uso 195 canciones (8,4 horas) generadas integramente por Flash en el servidor del autor. Para cada cancion se renderizo de nuevo con el latente del DiT guardado y se codifico ese render con el VAE de YuE2, obteniendo el mismo audio en ambos espacios. La red se entreno con perdida L1 + L2 sobre los latentes durante 6000 pasos, aproximadamente 7,5 minutos en una H100. Se reservaron 8 canciones de Flash como conjunto de validacion. En esas 8 canciones, el modelo alcanza un R² de 0,62 sobre la variacion del latente real, una diferencia media log-mel de 3,1 dB tras decodificar y un 97% de coincidencia en la dispersion de latentes. El autor indica que probo a agudizar el modelo entrenando a traves del decoder de Flash (sobre espectro y sobre forma de onda) y ambos enfoques empeoraron el resultado, por lo que se publica la version simple.

## Capacidades

- Conversion de audio musical real a latentes compatibles con ACE Music v1 Flash (128 canales, 25 fps).
- Extraccion de caracteristicas en el espacio latente de Flash para alimentar su DiT o su decoder.
- Continuacion de canciones: con el latente de una cancion real, el DiT puede continuar desde ese punto conservando el sonido original.
- Procesado de canciones largas mediante fragmentos de 40 segundos con solape.
- No es un modelo de generacion de texto ni de codigo; no tiene tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Continuacion de canciones en ACE Music v1 Flash: se codifica una cancion real con `flash_encode.py` y se entrega el latente resultante al DiT de Flash como "parte ya escrita", de modo que la generacion continua respeta el timbre y la estructura del audio original.
- Edicion o variacion de audio existente en el espacio latente: al disponer del latente de una pista, se pueden aplicar modificaciones en ese espacio y decodificar de vuelta con el decoder de Flash.
- Investigacion sobre espacios latentes de audio musical: permite comparar la representacion de YuE2 con la de Flash y estudiar la transferencia entre ambos VAEs.
- Prototipado de pipelines de musica generativa: sirve como pieza intermedia en un flujo que combine un tokenizer de audio (por ejemplo, el tokenizer de Flash) con el latente traducido.
- Analisis y reconstruccion de audio: el script permite codificar y decodificar de vuelta para comprobar cuanto se conserva del original (util para estudiar perdida de detalle).
- Experimentos academicos de aprendizaje de representaciones: el modelo y su conjunto de validacion de 8 canciones sirven como caso de estudio de traduccion entre latentes con arquitectura convolucional pequena.
- Uso personal en proyectos no comerciales de musica: cualquier aplicacion de aprendizaje o proyecto personal bajo la licencia comunitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas propias sobre 8 canciones reservadas:

| Metrica | Resultado |
|---|---|
| R² sobre la variacion del latente real | 0,62 |
| Diferencia media log-mel tras decodificar | 3,1 dB |
| Coincidencia de dispersion de latentes | 97% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el traductor pesa 171 MB en safetensors y la red tiene 43 millones de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el autor entreno en una H100, pero solo para el entrenamiento (7,5 minutos).
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060 o superior, e incluso en CPU para uso puntual).
- Opciones de despliegue: script `flash_encode.py` con PyTorch, `transformers==4.57.6`, `safetensors`, `soundfile`, `soxr` y `numpy`; la decodificacion requiere el codigo y los pesos del decoder de ACE Music v1 Flash.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables publicados en la informacion proporcionada; se trata de un traductor especifico entre dos VAEs concretos (YuE2 y ACE Music v1 Flash) sin equivalentes directos documentados.

## Limitaciones y advertencias

- Es un experimento temprano y de calidad limitada; el autor advierte que se nota la diferencia respecto al original.
- No es el encoder oficial de Flash, sino una traduccion aprendida solo con canciones generadas por Flash; las grabaciones reales quedan mas lejos de la distribucion de entrenamiento.
- La decodificacion resulta algo apagada: conserva el sonido general pero pierde detalle fino.
- Aprendio con los niveles de volumen de Flash, que son bajos; masters mas altos pueden devolverse unos dB mas bajos y con clipping (se sugiere `--gain-db -6`).
- Requiere el VAE de YuE2, con licencia CC BY-NC 4.0, que se descarga automaticamente la primera vez.
- Los latentes deben guardarse en orden de filas; un array transpuesto se lee de forma desordenada en las herramientas de Flash y decodifica como ruido (el script ya lo gestiona).
- Licencia ACE Music v1 Flash Community License: solo investigacion, aprendizaje y proyectos personales; no se permite uso comercial.
- Modelo independiente de la comunidad, no afiliado ni respaldado por ACE Music.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto); el riesgo principal es la perdida de fidelidad en la reconstruccion del audio.
- No hay informacion sobre sesgos, idiomas ni cobertura fuera del dominio musical.

## Enlaces

- Hugging Face: https://huggingface.co/lopho/ACE-Music-v1-Flash-Latent-Encoder
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Codigo de ACE Music v1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash
- VAE de YuE2: https://huggingface.co/m-a-p/YuE2-Vae
- Tokenizer de audio de Flash: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Sitio de ACE Music: https://acemusic.ai
