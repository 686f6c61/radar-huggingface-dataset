# mark-0207/iteron-pauliwave-0.1

## Resumen

Iteron PauliWave 0.1 es una red neuronal de 17.729.907 parámetros que aprende una función de onda cuántica antisimétrica universal para átomos, iones, moléculas diatómicas y clústeres poliatómicos con número atómico Z entre 1 y 36 (el currículo entrenado cubre Z = 1 a 18). Lo desarrolla el usuario mark-0207 y se distribuye en Hugging Face bajo licencia Apache 2.0, con pesos en safetensors y un checkpoint de entrenamiento completo en PyTorch.

El modelo no se entrena con etiquetas DFT o CCSD(T) precalculadas: aprende directamente del hamiltoniano de Schrödinger ab initio mediante Variational Monte Carlo (VMC) con un generador procedural de sistemas cuánticos que no requiere ningún dataset externo. La arquitectura combina un Graph-Transformer bipartito con invariancia E(3) entre electrones y núcleos, determinantes de Slater dinámicos condicionados por los núcleos y condiciones de cusp de Kato analíticas para las interacciones electrón-electrón y electrón-núcleo.

Es relevante porque propone un enfoque de "universo cuántico infinito" en el que un único modelo paramétrico aproxima estados fundamentales de sistemas no vistos, algo poco habitual frente a los modelos específicos por molécula. No obstante, el propio autor advierte de que el entrenamiento se limitó a 7.400 pasos por falta de hardware y tiempo, lo que se refleja en errores relativos del orden del 2,5 % en los sistemas evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Graph-Transformer bipartito con invariancia E(3), determinantes de Slater dinámicos y condiciones de cusp de Kato |
| Parámetros totales | 17.729.907 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el "contexto" es el número de electrones y núcleos del sistema físico) |
| Tipos de cuantización | No disponible (el autor indica fp32 obligatorio para el cálculo exacto del laplaciano de segundo orden) |
| Idiomas soportados | Inglés (documentación y etiquetas; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (inferencia) y checkpoint PyTorch `.pt` con optimizador AdamW y estado RNG |

Otras especificaciones de la arquitectura:

| Ajuste | Valor |
|---|---|
| Dimensión oculta / capas / cabezas | 512 / 4 / 8 |
| Características RBF / determinantes | 16 / 16 |
| Número atómico máximo (`max_z`) | 36 |
| Orbitales máximos por espín | 24 |
| Precisión | fp32 |
| Paso del checkpoint | 7400 |
| Mejor error relativo medio interno zero-shot | 2,14 % |

## Arquitectura y entrenamiento

El núcleo del modelo es un Graph-Transformer bipartito con invariancia E(3) que aplica atención cruzada entre electrones y núcleos, además de auto-atención electrón-electrón con conciencia de espín. La atención cruzada está diseñada para ser segura bajo doble retropropagación (C²), requisito necesario para calcular el laplaciano de segundo orden que aparece en el hamiltoniano. La cabeza de salida es un determinante de Slater dinámico condicionado por los núcleos, calculado en dominio logarítmico mediante `slogdet` multi-determinante, con exponentes orbitales según las reglas de Slater e imposición analítica exacta de las condiciones de cusp de Kato (1/4 y 1/2 para electrón-electrón, −Z_I para electrón-núcleo).

El entrenamiento se realiza mediante VMC con un generador procedural de sistemas cuánticos que muestrea átomos, iones, diatomas estiradas o comprimidas y clústeres 3D no vistos cada pocos pasos, sin dataset externo. Para equilibrar los gradientes entre átomos ligeros (H, He) y pesados (Ne, Ar) se aplica un escalado de energía de Thomas-Fermi proporcional a la suma de Z_I^2.4. El checkpoint distribuido corresponde al paso 7400 de entrenamiento, con 7.400 pasos en total, una cifra que el autor califica explícitamente de muy pequeña por limitaciones de hardware y tiempo.

## Capacidades

- Cálculo de energías de estado fundamental zero-shot (en Hartree) para átomos, iones y moléculas pequeñas no vistos, mediante muestreo VMC de Metropolis-Hastings.
- Generación de curvas de disociación de diatomas: superficies de energía potencial E(R) en función de la longitud de enlace R (en Bohr).
- Exportación de configuraciones electrónicas muestreadas de |Ψ_θ|² en formato `.xyz` para visualización 3D.
- Entrenamiento zero-dataset con sistemas procedurales infinitos y balanceo energético Thomas-Fermi Z^2.4.
- Soporte de números atómicos hasta Z = 36 en la arquitectura (currículo entrenado hasta Z = 18).
- Determinantes de Slater multi-determinante (16 determinantes) con orbitales máximos de 24 por espín.
- No dispone de generación de texto, razonamiento lingüístico, código, visión ni tool calling: es un modelo de física computacional, no un modelo de lenguaje.

## Casos de uso

- Cálculo de energías de estado fundamental para átomos e iones ligeros: el modelo puede estimar E₀ en Hartree para especies como H, He, Li, Be, B, C, N u O sin reentrenamiento, útil como aproximación rápida en cribado de propiedades atómicas.
- Generación de curvas de disociación de moléculas diatómicas: mediante el comando `pauliwave dissociate` se obtiene la superficie E(R) para longitudes de enlace en Bohr, aplicable a estudios de equilibrio y ruptura de enlace en H₂ y sistemas similares.
- Exploración de configuraciones electrónicas en 3D: el comando `pauliwave xyz` muestrea configuraciones de |Ψ_θ|² y las exporta en `.xyz`, lo que permite inspeccionar la densidad electrónica en herramientas de visualización molecular.
- Prototipado de métodos VMC: el checkpoint incluye el estado completo de AdamW y RNG, de modo que investigadores pueden reanudar el entrenamiento en Colab o con GPU propia para extender el currículo a Z = 36.
- Validación de arquitecturas de neural wavefunctions: el código y los pesos sirven como referencia reproducible para comparar Graph-Transformers con invariancia E(3) frente a enfoques alternativos como FermiNet o Psiformer.
- Docencia e investigación en química cuántica computacional: el modelo ilustra cómo imponer condiciones de cusp de Kato analíticas y determinantes de Slater dinámicos en una red neuronal diferenciable, con ejemplos ejecutables en CPU.

## Benchmarks y rendimiento

Re-ejecución verificada localmente en CPU con el checkpoint del paso 7400 (`pauliwave eval --ckpt checkpoints/best.pt --systems H He H2 Li Be LiH B C N O --walkers 64`). Las energías son estimaciones variacionales en Hartree; ± es el error estándar de la media (`e_se_ha`). Error relativo absoluto medio sobre los 10 sistemas: 2,50 %.

| Sistema | PauliWave 0.1 (Ha) | Exacto / Ref (Ha) | Error rel. |
|---|---|---|---|
| H | −0,4962 ± 0,0023 | −0,5000 | +0,77 % |
| He | −2,9452 ± 0,0264 | −2,9037 | −1,43 % |
| H2 | −1,1334 ± 0,0304 | −1,1745 | +3,50 % |
| Li | −7,2231 ± 0,0932 | −7,4781 | +3,41 % |
| Be | −14,9009 ± 0,0965 | −14,6674 | −1,59 % |
| LiH | −7,2426 ± 0,1222 | −8,0705 | +10,26 % |
| B | −24,9343 ± 0,2060 | −24,6539 | −1,14 % |

El autor reporta además un `best_rel_err` interno de 2,14 % en el benchmark zero-shot del `UniversalVMCTrainer` sobre H, He, H2, Li, Be y LiH. En la curva de disociación H–H se observa un mínimo de aproximadamente −1,11 Ha cerca de R ≈ 1,4 Bohr (equilibrio de H₂ en el código: 1,4011 Bohr; referencia −1,174476 Ha), ascendiendo a ≈ −0,85 Ha en R = 4,5 Bohr.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 17,7 M de parámetros en fp32 los pesos ocupan aproximadamente 71 MB, pero el coste dominante es el muestreo VMC (walkers y cálculo del laplaciano), no los pesos.
- GPU recomendadas: no disponible; el autor indica que la evaluación se ejecutó en CPU con 64 walkers.
- Cabe en GPU de consumo: sí, por tamaño de pesos cualquier GPU con más de 1 GB de VRAM podría alojar los parámetros; el cuello de botella es el cómputo del laplaciano de segundo orden en fp32.
- Opciones de despliegue: el proyecto se distribuye como librería Python (`pauliwave`) con comandos `pauliwave eval`, `pauliwave dissociate`, `pauliwave xyz` y `pauliwave train`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la evaluación con 64 walkers sobre 10 sistemas se ejecutó en CPU sin cifras publicadas de tiempo.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. Como referencia conceptual, los enfoques comparables en la literatura de neural wavefunctions son FermiNet, Psiformer y DeepQMC, pero no se proporcionan datos de parámetros, contexto ni rendimiento de esos modelos en la documentación de esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Iteron PauliWave 0.1 | 17.729.907 | No aplica (sistema físico) | Apache 2.0 | Hugging Face + GitHub |
| FermiNet | No disponible | No aplica | No disponible | No disponible |
| Psiformer | No disponible | No aplica | No disponible | No disponible |
| DeepQMC | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenamiento muy corto: el autor advierte explícitamente de que solo se completaron 7.400 pasos por falta de hardware y tiempo, lo que limita la precisión alcanzada.
- Error relativo elevado en algunos sistemas: LiH presenta un +10,26 % de error y H2 un +3,50 %, valores insuficientes para aplicaciones de química cuántica de precisión.
- Precisión fp32 obligatoria: el cálculo exacto del laplaciano de segundo orden impide usar cuantizaciones de menor precisión, lo que descarta optimizaciones habituales de despliegue.
- Cobertura limitada del currículo: aunque la arquitectura admite Z hasta 36, el currículo entrenado solo cubre Z = 1 a 18, por lo que los elementos pesados no están validados.
- Muestreo estocástico: las energías VMC tienen error estadístico (barras de error estándar de la media), de modo que las re-ejecuciones varían dentro de esos márgenes.
- Sin capacidades de lenguaje: el modelo no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM como MMLU o HumanEval.
- Sesgos conocidos: no se documentan sesgos específicos, pero el generador procedural podría infrarrepresentar configuraciones electrónicas de alta correlación.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el autor no impone restricciones adicionales conocidas.
- Caveat para producción: los resultados publicados son de validación interna y no han pasado por revisión por pares ni por comparación independiente con métodos de referencia como CCSD(T) a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/iteron-pauliwave-0.1
- GitHub: https://github.com/markzero-27/iteron-pauliwave-0.1
- Colab (continuar entrenamiento): https://colab.research.google.com/drive/1RRtHsVREvcLI9mLluvRav9hlCPEyoJY1?usp=sharing
- Licencia: https://huggingface.co/mark-0207/iteron-pauliwave-0.1/blob/main/LICENSE
- Documentación de checkpoint y pesos: `docs/CHECKPOINT_AND_WEIGHTS.md` (en el repositorio)
- Formas de parámetros: `docs/parameter_shapes.csv` (en el repositorio)
- Curva de disociación H–H digitalizada: `docs/h2_dissociation_curve_from_model_png.csv` (en el repositorio)
