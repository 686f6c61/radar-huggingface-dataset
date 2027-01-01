# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b

## Resumen
FO-b-PMX-K16-2B es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula, que explora modelos conservativos basados en potencial escalar y mecánica lagrangiana. No es un transformer: tiene dos capas sin bloques de atención y 76.578.318 parámetros, entrenado sobre OpenWebText durante 2,13 mil millones de tokens. Su peculiaridad es que se entrena como un flujo de gradiente de primer orden (sin velocidad), con dieciséis pozos exactos de modo Poisson acoplados a un potencial gaussiano anisótropo.

El modelo existe para una ablación mecanística pre-registrada: comparar el paso de primer orden frente al de segundo orden (con velocidad) y la presencia de pozos frente a su ausencia, todo con idéntico presupuesto de tokens y semilla. En OpenWebText con bloque de 512 alcanza una perplejidad convergida de 45,73, un 5,5 % por detrás de su gemelo de segundo orden (43,34) y un 7,1 % por detrás de un GPT-2 de ocho capas emparejado (42,69).

Su relevancia es de investigación: documenta que la brecha entre primer y segundo orden aparece de golpe en un único episodio entre los pasos 45.500 y 49.500, y que a partir de ahí el modelo depende críticamente de su fuerza de pares. No está pensado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo conservativo de 2 capas con potencial escalar y dieciséis pozos de modo Poisson exactos (etiquetas: parflm, fully-conservative, no-attention-block) |
| Parámetros totales | 76.578.318 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; evaluado con bloque de 512 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (librería pytorch; el repo ocupa 1,8 GB) |

## Arquitectura y entrenamiento
El modelo es una alternativa no transformer en la que el estado se actualiza mediante un integrador exacto de dinámica conservativa: en cada paso de capa los modos rígidos del potencial Vθ y los pozos se relajan de forma exacta, y el resto de fuerzas aplica la regla de gradiente h ← h + (Δt²/2m) f(h), sin variable de velocidad. La variante PMX-K16 combina un potencial gaussiano anisótropo con dieciséis pozos exactos de modo Poisson; el sufijo FO-b indica que el entrenamiento se realiza como flujo de gradiente de primer orden. Los metadatos citan técnicas de geometría riemanniana, geodésicas con métrica de Jacobi, espacio de Fock, integrador BAOAB/CfC y gradientes vivos, propias de la familia SemSimula.

Se entrenó con 2.129.920.000 tokens (130.000 pasos × 32 × 512) tomados como ventanas aleatorias de un pool de OpenWebText de 2,0 mil millones de tokens, con los mismos lotes, ventanas de evaluación, calendario de tasa de aprendizaje y semilla que su gemelo de segundo orden PMX-K16-2B, lo que permite comparación emparejada por paso. El paso de primer orden no añade parámetros y el coeficiente de amortiguación γ queda sin uso. La evaluación se hace en el fichero de validación propio de la escalera, a bloque 512.

## Capacidades
- Generación de texto en inglés sobre el dominio de OpenWebText.
- Modelado autorregresivo de ventanas de contexto; evaluado con bloques de 512 tokens.
- Ablación controlada de mecanismos: primera frente a segunda derivada y pozos de modo Poisson activados o desactivados en inferencia.
- Integración exacta de modos rígidos, lo que evita la integración numérica de los pozos.
- Soporte de tool calling / function calling: no disponible.
- Razonamiento agéntico o de varios pasos: no disponible.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidad especial: modelo de solo investigación, con control de la fuerza de pares en tiempo de inferencia; apagarla cuesta 0,89 nats por token en el mejor checkpoint.

## Casos de uso
- Estudio de dinámica de entrenamiento: replicar la comparación emparejada FO-b-PMX-K16-2B frente a PMX-K16-2B, SR2-2B y G2B con la misma semilla y presupuesto para aislar el efecto del orden del integrador.
- Investigación en modelos conservativos: usar el potencial escalar Vθ y los pozos de modo Poisson como banco de pruebas para alternativas no transformer y sin atención.
- Análisis de puntos de inflexión en el entrenamiento: inspeccionar el intervalo de pasos 45.500 a 49.500, donde se abre toda la brecha.
- Ablación de componentes en inferencia: desactivar la fuerza de pares para cuantificar el respaldo que cada mecanismo aporta en un checkpoint dado.
- Reproducción de resultados de la escalera SemSimula: verificar la perplejidad declarada de 45,73 (media de 45,54, 46,32 y 45,32) sobre el fichero de validación compartido.
- Referencia docente: ilustrar cómo la métrica de Jacobi, el espacio de Fock y los integradores exactos se trasladan a un modelo de lenguaje entrenable con perplexidad comparable a un GPT-2 pequeño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Capas | Tokens | PPL convergida | Diferencia de este modelo |
|---|---:|---:|---:|---:|
| FO-b-PMX-K16-2B (este) | 2 | 2,13B | 45,73 | — |
| PMX-K16-2B (segundo orden, mismos pozos) | 2 | 2,13B | 43,34 | +5,5 % |
| FO-b-2B (sin pozos) | 2 | 2,13B | 49,84 | −8,2 % |
| SR2-2B (segundo orden, sin pozos) | 2 | 2,13B | 48,58 | −5,9 % |
| FO-b-PMX-K16 (0,53B) | 2 | 0,53B | 53,73 | −14,9 % |
| PMX-K16 (0,53B) | 2 | 0,53B | 54,24 | −15,7 % |
| GPT-2 de 8 capas emparejado (G2B) | 8 | 2,13B | 42,69 | +7,1 % |

Perplejidad convergida = media de las tres últimas evaluaciones (45,54; 46,32; 45,32). Mejor resultado: 44,70 en el paso 126.500; final: 45,32. La brecha frente a PMX-K16-2B es de 0,0535 nats (positiva cuando el modelo de primer orden va por detrás); a 0,53B tokens era de −0,009 nats. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como cifra del autor; con 76.578.318 parámetros en puntos flotantes de 32 bits rondaría 0,3 GB de pesos, y el repositorio completo ocupa 1,8 GB.
- GPU recomendadas: no disponibles; el tamaño en parámetros permite inferencia en GPU de consumo, si bien no se indica un modelo concreto.
- Opciones de despliegue: librería PyTorch según la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no está declarado.
- Latencia y throughput: no disponibles.
- Restricción operativa reseñable: la inferencia requiere implementar el integrador exacto de los pozos y la fuerza de pares, no un bucle de atención estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Capas | Contexto | PPL (OpenWebText, bloque 512) | Licencia |
|---|---:|---:|---|---:|---|
| FO-b-PMX-K16-2B | 76,6M | 2 | no disponible | 45,73 | CC-BY-4.0 |
| PMX-K16-2B | 76,6M | 2 | no disponible | 43,34 | no disponible |
| SR2-2B | no disponible | 2 | no disponible | 48,58 | no disponible |
| GPT-2 emparejado (G2B) | 33,7M | 8 | no disponible | 42,69 | no disponible |

Los cuatro comparten el mismo pool de OpenWebText y el mismo presupuesto de 2,13B tokens, de modo que las cifras son directamente comparables entre sí. El modelo de referencia GPT-2 tiene casi la mitad de parámetros y el triple de capas, por lo que el autor advierte que las proporciones son orientativas y no una comparación de eficiencia homogénea.

## Limitaciones y advertencias
- Solo ha sido evaluado en perplejidad sobre OpenWebText; no hay resultados en tareas de razonamiento, código, matemáticas o seguimiento de instrucciones.
- El modelo queda 0,054 nats y un 5,5 % por detrás de su gemelo de segundo orden con el mismo presupuesto, y un 7,1 % por detrás del GPT-2 emparejado.
- La brecha no se distribuye de forma gradual: se abre íntegramente entre los pasos 45.500 y 49.500, en el pico de la tasa de aprendizaje, y su causa no está establecida.
- Con los pozos activados, el modelo depende fuertemente de la fuerza de pares: desactivarla en inferencia cuesta 0,89 nats por token en el mejor checkpoint, frente a 0,02 en PMX-K16-2B.
- Los pozos no sustituyen a la velocidad en este presupuesto: con pozos la desventaja del primer orden (0,054 nats) es mayor que sin ellos (0,025 nats).
- La brecha de primer frente a segundo orden empeora con el entrenamiento: era favorable (−0,009 nats) a 0,53B tokens y desfavorable (+0,054 nats) a 2,13B.
- Las métricas están marcadas como no verificadas; provienen únicamente del autor y de un fichero de validación propio de la escalera, no del estándar de evaluación de OpenWebText.
- Solo inglés; no hay información sobre sesgos, riesgo de alucinación ni sobre cuantizaciones o formatos de pesos.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación, con 0 descargas y 0 likes en el momento de la consulta, y sin herramientas de despliegue estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob-2b
- Gemelo de segundo orden PMX-K16-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-2b
- Variante a 0,53B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2-fob
- Sin pozos FO-b-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob-2b
- Segundo orden sin pozos SR2-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección de 2B tokens: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
