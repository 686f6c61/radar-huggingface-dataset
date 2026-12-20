# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` (FO-b-CODE) es un modelo de lenguaje experimental de tipo *conservative language model* desarrollado por el usuario `dimitarpg13` dentro de la familia de investigación *Semantic Simulation* (SemSimula). No es un transformer: se trata de un modelo sin atención (*attention-free*) formulado como un flujo de gradiente de primer orden sobre un potencial escalar de Lagrangiano, con memoria constante durante la inferencia. El modelo está entrenado sobre código Python (CodeParrot clean) con un presupuesto exacto de 315.392.000 tokens.

Su relevancia es metodológica: forma parte de un estudio pre-registrado de tipo *ladder* que compara arquitecturas de primer orden frente a segundo orden (con velocidad e inercia) manteniendo idénticos datos, semillas y calendario de aprendizaje. El resultado principal es que, sin pozos de potencial (*wells*), el modelo de primer orden queda un 9,2 % por detrás de su gemelo de segundo orden (perplejidad 6,55 frente a 6,00), la mayor brecha observada en cualquier corpus del estudio.

El repositorio ocupa 0,3 GB y se distribuye bajo licencia CC-BY-4.0. El sufijo `d384-l2-none-norc-sr2-fob` indica dimensión 384, 2 capas, sin *wells* ni *residual connections* (`norc`), configuración SR2 y variante *first-order b*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model sin atención (non-transformer, attention-free), flujo de gradiente de primer orden sobre potencial escalar; integrador BAOAB, potencial gaussiano anisotrópico, geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluación realizada a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (`pytorch`, `library_name: pytorch`); pesos en safetensors no confirmados |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un *conservative language model*: en lugar de mecanismos de atención, modela la dinámica del estado oculto como un sistema físico conservativo con un potencial escalar. La variante FO-b ("true first-order gradient flow") relaja exactamente los modos rígidos (*stiff modes*) sin introducir variable de velocidad, lo que elimina la dinámica de segundo orden (inercia) presente en su gemelo SO-CODE. El repositorio incluye etiquetas que apuntan a formulaciones con espacio de Fock (`parflm`), potencial gaussiano anisotrópico y geometría riemanniana de geodésicas, además de un esquema de memoria constante en inferencia.

El entrenamiento se realizó en una única sesión de 19.250 pasos con tamaño de lote 32 y secuencia 512, lo que suma exactamente 315.392.000 tokens de `codeparrot/codeparrot-clean-train`. Se empleó el calendario WSD de la escalera durante 16.250 pasos y después 3.000 pasos a la tasa de aprendizaje mínima, con la curva de TinyStories. El conjunto de validación es un split a nivel de fichero de `codeparrot/codeparrot-clean-valid` (primeros 2M de tokens), de modo que ningún fichero aparece en ambos conjuntos. El preprocesado convierte cada nivel de indentación de cuatro espacios en un tabulador. Ambos gemelos parten del paso 0 con semilla 0 y los mismos lotes. La ejecución duró 5,65 horas, sin disparos del watchdog, con norma de gradiente mediana de 0,67 y máxima de 1,83 durante el warmup; los monitores de fuga (`SCAF leak monitor` y *trained leak probe*) se reportaron limpios.

## Capacidades

- Generación de texto autoregresiva en inglés, orientada específicamente a código Python.
- Modelado de dependencias de largo alcance en código: el autor reporta que el modelo localiza ocurrencias previas de identificadores tan bien como su gemelo de segundo orden, aunque las aprovecha peor.
- Inferencia con memoria constante, al no emplear atención.
- No se documenta soporte de *tool calling*, *function calling*, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma del repositorio.
- No se documenta ningún modo especial de generación ni etiquetas think.

## Casos de uso

- Investigación sobre arquitecturas alternativas al transformer: el modelo sirve como brazo experimental controlado para medir el efecto de eliminar la dinámica de segundo orden en un flujo conservativo, comparándolo paso a paso con SO-CODE sobre los mismos lotes.
- Estudio de ablación de mecanismos: al compartir presupuesto de tokens y calendario con su gemelo, permite aislar el impacto de la inercia en el modelado de código sin confundirlo con cambios en datos o hiperparámetros.
- Reproducción de resultados pre-registrados: los ficheros de notas del autor (`Code_Set_First_vs_Second_Order.md`) definen predicciones CODE1–CODE5 que pueden verificarse ejecutando el modelo sobre el split de validación de CodeParrot.
- Análisis de perplejidad por ventana: con 512 tokens de bloque y evaluación sobre 2M de tokens, es adecuado para estudiar cómo varía la perplejidad según la distancia a ocurrencias previas de identificadores.
- Prototipado de inferencia de memoria constante: útil para validar en la práctica si un modelo sin atención mantiene calidad aceptable en tareas de completado de código con recursos acotados.
- Base para experimentos con pozos de potencial: el par equivalente con dos pozos de Poisson (PM2-CODE / FO-b-PM2-CODE) muestra que añadir *wells* invierte la ventaja en código, por lo que este modelo sirve como referencia sin pozos en esa comparación.
- Docencia y divulgación: ejemplo reproducible de modelo de lenguaje formulado como sistema físico conservativo, con métricas de salud de entrenamiento publicadas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Contexto |
|---|---|---|
| Perplejidad de validación (bloque 512, asentada) | 6,5487 | Media de las tres últimas evaluaciones de 500 pasos a bloque 512, sobre los primeros 2M de tokens de `codeparrot/codeparrot-clean-valid` |

Resultados comparativos reportados por el autor en la model card:

| Par | Corpus, tokens | Segundo orden | Primer orden | Primer orden frente a segundo |
|---|---|---|---|---|
| OpenWebText, sin wells | 532,5M | SR2: 58,32 | FO-b-OWT: 61,16 | +4,9 % |
| TinyStories, FO-b, sin wells | 315M | SO-TS: 5,16 | FO-b-TS: 5,28 | +2,3 % |
| Python code, FO-b, sin wells | 315M | SO-CODE: 6,00 | FO-b-CODE: 6,55 | +9,2 % |
| Python code, con 2 pozos de modo Poisson | 315M | PM2-CODE: 5,71 | FO-b-PM2-CODE: 5,62 | −1,6 % |

Otros datos aportados por el autor: frente a un GPT-2 emparejado (d = 384, L = 8) entrenado con los mismos tokens y calendario, que se asienta en 4,96, este modelo queda un 32,0 % por detrás (su gemelo, un 20,9 %); ese transformer no está publicado en el Hub. La brecha emparejada por paso se sitúa entre +9,1 % y +9,5 % en las siete últimas evaluaciones (pasos 16.000–19.000), con correlación de 0,996 entre brazos, y FO-b-CODE es peor en el 98 % de las ventanas de validación de 512 tokens. Las predicciones pre-registradas CODE1 y CODE2 se marcaron como acertadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,3 GB, lo que sugiere un modelo pequeño que probablemente cabe en GPU de consumo, pero el número de parámetros no se publica y no se puede confirmar.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repositorio es plausible en tarjetas con 8–16 GB, pero no hay dato oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El modelo se distribuye como código y pesos PyTorch (`library_name: pytorch`), por lo que el despliegue requeriría cargar el modelo con su implementación propia.
- Latencia y throughput: no disponible. El autor sí reporta que la inferencia tiene memoria constante por construcción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad en code (CodeParrot clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-CODE (este modelo) | no disponible | no disponible (evaluado a 512) | 6,55 (asentada), 6,43 (mejor) | CC-BY-4.0 | Hub, `dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob` |
| SO-CODE (gemelo de segundo orden) | no disponible | no disponible | 6,00 | CC-BY-4.0 | Hub, `dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2` |
| FO-b-PM2-CODE (con 2 pozos de Poisson) | no disponible | no disponible | 5,62 | CC-BY-4.0 | Hub, `dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob` |
| GPT-2 emparejado (d = 384, L = 8) | no disponible | no disponible | 4,96 | no disponible | No publicado en el Hub según el autor |

## Limitaciones y advertencias

- Es un modelo de investigación, no un modelo listo para producción: no hay documentación de cuantizaciones, servidores de inferencia ni API estándar.
- Rendimiento claramente inferior a su gemelo de segundo orden en código sin pozos (+9,2 % de perplejidad) y un 32,0 % por detrás de un transformer GPT-2 emparejado.
- La brecha frente al transformer emparejado es mayor que la de su gemelo (+20,9 %), lo que sugiere que el primer orden penaliza especialmente el modelado de código.
- Solo inglés y solo código Python; no hay evidencia de capacidades multilingües ni de otros dominios.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 315M de tokens de entrenamiento, la generación de código complejo o de APIs poco frecuentes será limitada.
- La perplejidad declarada no está verificada (`verified: false` en el model-index) y procede del propio autor.
- Los controles de asentamiento del estudio fallan "por su letra" según el propio autor (deriva de −0,020 y −0,023 nats sobre los últimos 3.000 pasos frente a una dispersión residual de 0,015), aunque ambos brazos caen juntos y la brecha emparejada se mueve solo 0,003 nats.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones de los datos de CodeParrot subyacentes.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SO-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Variante con dos pozos de Poisson (PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Variante de primer orden con dos pozos (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Gemelo OpenWebText (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Gemelo OpenWebText de primer orden (FO-b-OWT): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Gemelo TinyStories (SO-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Gemelo TinyStories de primer orden (FO-b-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Notas pre-registradas del estudio: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Set_First_vs_Second_Order.md
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validación: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
